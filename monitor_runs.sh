#!/usr/bin/env bash
set -u

# monitor_runs.sh — flicker-free dashboard (PhD edition)
#
# Performance:
#   - ONE python3 call processes all 48 files at once
#   - update_values() buffers the entire frame into $OUT, flushes atomically
#
# PhD additions vs original:
#   - Stall detection: running files that stop growing are flagged [STALL]
#   - Resize-adaptive TUI layout with compact/standard/wide table rendering
#   - Per-model mini progress bar in the model summary section
#   - Accuracy trend arrows (up/down/flat) tracked across refreshes
#   - Completion rate EMA shown with confidence (stable vs fluctuating)
#   - Unicode bars (█░) for smoother, denser progress rendering
#
# Keybinds: q quit  r refresh  s cycle-sort  +/- speed
# Rendering:
#   - Default is Unicode
#   - Set MONITOR_CHARSET=ascii for universal fallback

LOG_DIR="logs/runs"
TOTAL_RUNS=60
LOGS_PER_RUN=100
REFRESH_SECONDS="${MONITOR_REFRESH_SECONDS:-1}"
ORIG_ARGS=("$@")

MODELS=(   "llama32_3b_q4km" "phi4_q4ks" "qwen25_14b_q4km" )
DATASETS=( "aviation" "copa" "causalbench" "counterbench" "aviation_causal_v3" )
VARIANTS=( "minimal_assumption" "baseline" "counterfactual_swap" "temporal_reversal" )

# Pre-build ordered file+key lists once
ALL_FILES=(); FILE_KEYS=(); ROW_KEYS=(); SORTED_ROWS=()
for _ds in "${DATASETS[@]}"; do
  for _mo in "${MODELS[@]}"; do
    ROW_KEYS+=("${_ds}|${_mo}")
    for _va in "${VARIANTS[@]}"; do
      if [[ "$_ds" == "aviation_causal_v3" ]]; then
        ALL_FILES+=("$LOG_DIR/${_ds}_binary_${_va}_${_mo}.jsonl")
      else
        ALL_FILES+=("$LOG_DIR/${_ds}_${_mo}_${_va}_v1.jsonl")
      fi
      FILE_KEYS+=("${_ds}|${_mo}|${_va}")
    done
  done
done

SORT_MODES=("default" "accuracy" "state" "model")
SORT_IDX="${MONITOR_SORT_IDX:-0}"
VIEW_MODES=("all" "complete" "incomplete")
VIEW_LABELS=("Complete view" "100% completion" "Pending")
VIEW_IDX="${MONITOR_VIEW_IDX:-0}"
PREV_TS=0; PREV_PROGRESS=0; EMA_RATE=0; PREV_RATE=0; EMA_ALPHA="0.25"
START_TS=$(date +%s)
LAST_COLS=0
CHARSET_MODE="${MONITOR_CHARSET:-unicode}"

SCRIPT_PATH="${BASH_SOURCE[0]}"
[[ "$SCRIPT_PATH" != /* ]] && SCRIPT_PATH="$PWD/$SCRIPT_PATH"
SCRIPT_MTIME=""

BOLD=$'\033[1m';       DIM=$'\033[2m';      RESET=$'\033[0m'
GREEN=$'\033[0;32m';   BGREEN=$'\033[1;32m'; CYAN=$'\033[0;36m'
YELLOW=$'\033[1;33m';  RED=$'\033[0;31m';   MAGENTA=$'\033[0;35m'
BLUE=$'\033[0;34m';    ORANGE=$'\033[38;5;208m'
SKY=$'\033[38;5;117m'; STEEL=$'\033[38;5;110m'; MINT=$'\033[38;5;121m'
SLATE=$'\033[38;5;244m'

# Adaptive layout globals
LAYOUT_MODE="wide"
PBAR_W=52
DS_W=13
MO_W=17
CELL_W=22
MBAR_W=8
CELL_STYLE="full"
H1="MINIMAL ASSUMPTION"
H2="BASELINE"
H3="COUNTERFACTUAL"
H4="TEMPORAL-REV"
CELL_SEP="  "

# Charset globals (ASCII default)
CHR_FILL="#"
CHR_EMPTY="."
CHR_BORDER_TOP="-"
CHR_BORDER_RULE="-"
CHR_BORDER_DOT="."

# ── Row layout ────────────────────────────────────────────────────────────────
#  1  ════════ top border
#  2  timestamp | elapsed
#  3  keybinds  (one place, here only)
#  4  ════════ sub-border
#  5  summary line
#  6  overall progress bar
#  7  ──────── table top rule
#  8  table column headers
#  9  ──────── header/data separator
# 10-32  12 data rows (blank line between rows)
# 34  ──────── table bottom rule
# 35  per-model accuracy header
# 36-40  3 model summary rows (blank line between rows)
R_HEADER=1; R_CONTROLS=1
R_SUMMARY=2; R_PROGRESS=3
R_TABLE_START=5
R_TABLE_PITCH=1
NUM_ROWS=$(( ${#DATASETS[@]} * ${#MODELS[@]} ))
R_TABLE_END=$(( R_TABLE_START + NUM_ROWS * R_TABLE_PITCH ))
R_MODEL_START=$(( R_TABLE_END + 2 ))

declare -A METRICS       # key -> "count\tem\tcorrect\taccuracy\tstate"
declare -A PREV_COUNTS   # stall detection: key -> count from last cycle
declare -A PREV_ACC      # trend arrows:    key -> accuracy from last cycle (per model)

cleanup() {
  printf '%s' "$RESET"
  tput rmcup 2>/dev/null || true
  tput cnorm 2>/dev/null || true
  printf '\n'
}
trap cleanup EXIT INT TERM
tput smcup 2>/dev/null || true
tput civis 2>/dev/null || true

cols() { tput cols 2>/dev/null || echo 120; }

repeat_char() {
  local n="$1" ch="$2" out="" i
  for (( i=0; i<n; i++ )); do
    out+="$ch"
  done
  printf '%s' "$out"
}

script_mtime() {
  local p="$1"
  stat -c %Y "$p" 2>/dev/null || stat -f %m "$p" 2>/dev/null || echo ""
}

reexec_with_latest() {
  printf '\033[2;1H\033[K  %s%s%s\n' "$BOLD$YELLOW" "monitor source changed -> reloading" "$RESET"
  export MONITOR_SORT_IDX="$SORT_IDX"
  export MONITOR_VIEW_IDX="$VIEW_IDX"
  export MONITOR_REFRESH_SECONDS="$REFRESH_SECONDS"
  export MONITOR_CHARSET="$CHARSET_MODE"
  exec "$SCRIPT_PATH" "${ORIG_ARGS[@]}"
}

check_self_update() {
  local now_mtime
  now_mtime=$(script_mtime "$SCRIPT_PATH")
  [[ -z "$now_mtime" ]] && return
  if [[ -n "$SCRIPT_MTIME" && "$now_mtime" != "$SCRIPT_MTIME" ]]; then
    SCRIPT_MTIME="$now_mtime"
    reexec_with_latest
  fi
  SCRIPT_MTIME="$now_mtime"
}

# ── Smooth Unicode bars ────────────────────────────────────────────────────────
mini_bar() {
  local cur="$1" tot="$2" w="${3:-8}" filled=0 bar="" i
  (( tot > 0 )) && filled=$(( cur * w / tot ))
  for (( i=0; i<filled; i++ )); do bar+="$CHR_FILL"; done
  for (( i=filled; i<w;  i++ )); do bar+="$CHR_EMPTY"; done
  printf '[%s]' "$bar"
}

progress_bar() {
  local cur="$1" tot="$2" w="${3:-52}" pct=0 filled=0 bar="" i
  (( tot > 0 )) && { pct=$(( cur*100/tot )); filled=$(( cur*w/tot )); }
  for (( i=0; i<filled; i++ )); do bar+="$CHR_FILL"; done
  for (( i=filled; i<w;  i++ )); do bar+="$CHR_EMPTY"; done
  printf '[%s] %3d%%' "$bar" "$pct"
}

progress_color() {
  local pct="$1"
  if (( pct == 0 )); then
    printf '%s' "$RED"
  elif (( pct < 25 )); then
    printf '%s' "$YELLOW"
  elif (( pct < 50 )); then
    printf '%s' "$ORANGE"
  elif (( pct < 75 )); then
    printf '%s' "$MAGENTA"
  elif (( pct < 95 )); then
    printf '%s' "$BLUE"
  else
    printf '%s' "$GREEN"
  fi
}

configure_charset() {
  case "$CHARSET_MODE" in
    ascii)
      CHR_FILL="#"
      CHR_EMPTY="."
      CHR_BORDER_TOP="-"
      CHR_BORDER_RULE="-"
      CHR_BORDER_DOT="."
      ;;
    *)
      CHR_FILL="█"
      CHR_EMPTY="░"
      CHR_BORDER_TOP="━"
      CHR_BORDER_RULE="━"
      CHR_BORDER_DOT="━"
      ;;
  esac
}

configure_layout() {
  local w="$1"
  local avail

  # Keep room for labels and counters, then spend remainder on bar width.
  PBAR_W=$(( w - 44 ))
  (( PBAR_W < 18 )) && PBAR_W=18
  (( PBAR_W > 70 )) && PBAR_W=70

  if (( w >= 170 )); then
    LAYOUT_MODE="wide"
    DS_W=13; MO_W=17; CELL_STYLE="full"
    H1="MINIMAL ASSUMPTION"; H2="BASELINE"; H3="COUNTERFACTUAL"; H4="TEMPORAL-REVERSAL"
  elif (( w >= 145 )); then
    LAYOUT_MODE="standard"
    DS_W=11; MO_W=15; CELL_STYLE="mid"
    H1="MINIMAL ASSUMPTION"; H2="BASELINE"; H3="COUNTERFACTUAL"; H4="TEMPORAL-REVERSAL"
  else
    LAYOUT_MODE="compact"
    DS_W=9; MO_W=13; CELL_STYLE="compact"
    H1="MIN"; H2="BASE"; H3="CFS"; H4="TEMP"
  fi

  # Compute cell width from actual terminal width so columns stay aligned.
  # Static chars: left pad(2) + idx(2) + 2 spaces + ds + mo + 4 leading cell spaces + safety(2).
  avail=$(( w - (2 + 2 + 2 + DS_W + MO_W + 4 + 2) ))
  CELL_W=$(( avail / 4 ))
  if [[ "$LAYOUT_MODE" == "wide" ]]; then
    (( CELL_W < 28 )) && CELL_W=28
    (( CELL_W > 40 )) && CELL_W=40
  elif [[ "$LAYOUT_MODE" == "standard" ]]; then
    (( CELL_W < 16 )) && CELL_W=16
    (( CELL_W > 24 )) && CELL_W=24
  else
    (( CELL_W < 12 )) && CELL_W=12
    (( CELL_W > 18 )) && CELL_W=18
  fi

  # Keep bar density proportional to the cell width for smoother visuals.
  MBAR_W=$(( CELL_W - 12 ))
  (( MBAR_W < 5 )) && MBAR_W=5
  (( MBAR_W > 12 )) && MBAR_W=12
}

banner_bar() {
  local w="$1" left=" $2 " right=" $3 " mid
  (( w < 20 )) && w=20
  local pad=$(( w - ${#left} - ${#right} - 2 ))
  (( pad < 2 )) && pad=2
  mid="$(printf '%*s' "$pad" '' | tr ' ' '-')"
  printf '+%s+\n' "${left}${mid}${right}"
}

trim() {
  local t="$1" w="$2"
  (( ${#t} > w )) && printf '%s~' "${t:0:w-1}" || printf '%s' "$t"
}

fmt_dur() {
  local h=$(( $1/3600 )) m=$(( ($1%3600)/60 )) s=$(( $1%60 ))
  (( h > 0 )) && printf '%dh%02dm%02ds' "$h" "$m" "$s" || printf '%dm%02ds' "$m" "$s"
}

acc_col() {
  local p="${1%%.*}"
  (( p <  50 )) && printf '%s' "$RED"    && return
  (( p <  75 )) && printf '%s' "$YELLOW" && return
  printf '%s' "$BGREEN"
}

# trend arrow compared to previous value; updates PREV_ACC[key]
trend_arrow() {
  local key="$1" now="${2%%.*}" prev
  prev="${PREV_ACC[$key]:-$now}"
  PREV_ACC[$key]="$now"
  local diff=$(( now - prev ))
  (( diff >  1 )) && printf '^' && return   # up
  (( diff < -1 )) && printf 'v' && return   # down
  printf '-'                                # flat
}

# ── single python3 call for ALL files ────────────────────────────────────────
batch_metrics() {
  local raw
  raw=$(python3 - "$LOGS_PER_RUN" "${ALL_FILES[@]}" 2>/dev/null <<'PY'
import json, sys
from pathlib import Path
n = int(sys.argv[1])
for p in sys.argv[2:]:
    path = Path(p)
    if not path.exists():
        print("0\t?\t0\t0.0\tpending"); continue
    try:
        lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    except:
        lines = []
    count = len(lines); correct = 0; latest_em = "?"
    for line in lines:
        try:
            d  = json.loads(line)
            sc = d.get("evaluation", {}).get("score")
            em = sc.get("em") if isinstance(sc, dict) else sc
            correct += int(em)
        except:
            pass
    if lines:
        try:
            d  = json.loads(lines[-1])
            sc = d.get("evaluation", {}).get("score")
            em = sc.get("em") if isinstance(sc, dict) else sc
            latest_em = em if em is not None else "?"
        except:
            latest_em = "?"
    acc   = correct / count * 100.0 if count else 0.0
    state = ("pending" if count == 0 else
             "running" if count < n  else
             "done"    if count == n else "overrun")
    print(f"{count}\t{latest_em}\t{correct}\t{acc:.1f}\t{state}")
PY
)
  local i=0
  while IFS= read -r line; do
    METRICS["${FILE_KEYS[$i]}"]="$line"
    (( i++ )) || true
  done <<< "$raw"
}

collect_metrics() {
  batch_metrics

  g_completed=0; g_running=0; g_pending=0; g_active=0; g_stalled=0
  g_total_progress=0; g_em_correct=0; g_em_lines=0

  local key ds mo va count em correct accuracy state
  for key in "${FILE_KEYS[@]}"; do
    IFS=$'\t' read -r count em correct accuracy state <<< "${METRICS[$key]:-0	?	0	0.0	pending}"

    (( g_total_progress += count ))
    (( g_em_lines       += count ))
    (( g_em_correct     += correct ))

    IFS='|' read -r ds mo va <<< "$key"
    if [[ "$ds" == "aviation_causal_v3" ]]; then
      local file="$LOG_DIR/${ds}_binary_${va}_${mo}.jsonl"
    else
      local file="$LOG_DIR/${ds}_${mo}_${va}_v1.jsonl"
    fi

    if [[ -f "$file" ]]; then
      if   (( count >= LOGS_PER_RUN )); then
        (( g_completed++ ))
      elif (( count > 0 )); then
        # stall detection: same count as last cycle?
        local prev_count="${PREV_COUNTS[$key]:-$count}"
        if (( count == prev_count )); then
          (( g_stalled++ ))
          METRICS[$key]="${count}	${em}	${correct}	${accuracy}	stalled"
        else
          (( g_running++ )); (( g_active++ ))
        fi
        PREV_COUNTS[$key]=$count
      else
        (( g_pending++ ))
      fi
    else
      (( g_pending++ ))
    fi
  done

  local now_ts; now_ts=$(date +%s)
  if (( PREV_TS == 0 )); then
    PREV_TS=$now_ts; PREV_PROGRESS=$g_total_progress
    g_rate="--"; g_rate_conf="warming"
  else
    local dt=$(( now_ts - PREV_TS ))
    local delta=$(( g_total_progress - PREV_PROGRESS ))
    if (( dt > 0 )); then
      PREV_RATE="$EMA_RATE"
      EMA_RATE=$(python3 -c \
        "a=$EMA_ALPHA;e=$EMA_RATE;r=$delta/$dt;print(f'{a*r+(1-a)*e:.2f}')")
    fi
    PREV_TS=$now_ts; PREV_PROGRESS=$g_total_progress
    g_rate="$EMA_RATE"
    g_rate_conf=$(python3 - "$PREV_RATE" "$EMA_RATE" <<'PY'
import sys
prev = float(sys.argv[1])
now = float(sys.argv[2])
diff = abs(now - prev)
if diff < 0.10:
    print("stable")
elif diff < 0.40:
    print("moderate")
else:
    print("volatile")
PY
)
  fi
}

# Build sorted dataset+model row ordering according to SORT_MODES[SORT_IDX].
build_sorted_rows() {
  local mode="${SORT_MODES[$SORT_IDX]}"
  SORTED_ROWS=("${ROW_KEYS[@]}")

  case "$mode" in
    default)
      return
      ;;
    model)
      # Sort by model first, then dataset for stable grouping.
      mapfile -t SORTED_ROWS < <(
        printf '%s\n' "${ROW_KEYS[@]}" | LC_ALL=C sort -t '|' -k2,2 -k1,1
      )
      return
      ;;
    accuracy|state)
      local key ds mo va
      local count em correct accuracy state
      local row_count row_correct row_done row_running row_stalled row_pending
      local acc10 state_score
      local -a ranking=()

      for key in "${ROW_KEYS[@]}"; do
        IFS='|' read -r ds mo <<< "$key"
        row_count=0; row_correct=0
        row_done=0; row_running=0; row_stalled=0; row_pending=0

        for va in "${VARIANTS[@]}"; do
          IFS=$'\t' read -r count em correct accuracy state \
            <<< "${METRICS[${ds}|${mo}|${va}]:-0	?	0	0.0	pending}"
          (( row_count += count ))
          (( row_correct += correct ))
          case "$state" in
            done)    (( row_done++ )) ;;
            running) (( row_running++ )) ;;
            stalled) (( row_stalled++ )) ;;
            *)       (( row_pending++ )) ;;
          esac
        done

        acc10=0
        (( row_count > 0 )) && acc10=$(( row_correct * 1000 / row_count ))

        # State priority: running > stalled > pending > done.
        if (( row_running > 0 )); then
          state_score=4
        elif (( row_stalled > 0 )); then
          state_score=3
        elif (( row_pending > 0 )); then
          state_score=2
        else
          state_score=1
        fi

        if [[ "$mode" == "accuracy" ]]; then
          ranking+=("$(printf '%06d\t%06d\t%s' "$acc10" "$row_count" "$key")")
        else
          ranking+=("$(printf '%02d\t%06d\t%06d\t%s' "$state_score" "$row_count" "$acc10" "$key")")
        fi
      done

      if [[ "$mode" == "accuracy" ]]; then
        mapfile -t SORTED_ROWS < <(
          printf '%s\n' "${ranking[@]}" | LC_ALL=C sort -t $'\t' -k1,1nr -k2,2nr -k3,3 | cut -f3
        )
      else
        mapfile -t SORTED_ROWS < <(
          printf '%s\n' "${ranking[@]}" | LC_ALL=C sort -t $'\t' -k1,1nr -k2,2nr -k3,3nr -k4,4 | cut -f4
        )
      fi
      return
      ;;
  esac
}

# Returns 0 when a dataset|model row should be visible in current VIEW mode.
row_visible_for_view() {
  local row_key="$1" ds mo va count
  local completed_variants=0

  IFS='|' read -r ds mo <<< "$row_key"
  for va in "${VARIANTS[@]}"; do
    IFS=$'\t' read -r count _ _ _ _ \
      <<< "${METRICS[${ds}|${mo}|${va}]:-0\t?\t0\t0.0\tpending}"
    (( count >= LOGS_PER_RUN )) && (( completed_variants++ ))
  done

  case "${VIEW_MODES[$VIEW_IDX]}" in
    all) return 0 ;;
    complete) (( completed_variants == ${#VARIANTS[@]} )) ; return ;;
    incomplete) (( completed_variants < ${#VARIANTS[@]} )) ; return ;;
  esac

  return 0
}

# ── draw static skeleton — called ONCE ───────────────────────────────────────
draw_frame() {
  local w; w=$(cols)
  configure_layout "$w"
  configure_charset

  local hbar; hbar="$(repeat_char "$w" "$CHR_BORDER_TOP")"
  local tbar; tbar="$(repeat_char "$w" "$CHR_BORDER_RULE")"
  local dbar; dbar="$(repeat_char "$w" "$CHR_BORDER_DOT")"
  printf '\033[2J'
  printf '\033[5;1H%s  %-3s %-*s %-*s %-*s %-*s %-*s %-*s%s' \
    "$BOLD$SKY" "#" "$DS_W" "DATASET" "$MO_W" "MODEL" \
    "$CELL_W" "$H1" "$CELL_W" "$H2" "$CELL_W" "$H3" "$CELL_W" "$H4" \
    "$RESET"
  printf '\033[%d;1H%s%s%s'  "$R_TABLE_END" "$SLATE" "$tbar" "$RESET"
  printf '\033[%d;1H%s%s━━ Model Health Summary ━━%s' "$((R_MODEL_START - 1))" "$BOLD" "$MINT" "$RESET"
}

# ── update live rows — buffered, single atomic flush ─────────────────────────
update_values() {
  local OUT="" now elapsed
  local cur_cols
  local -a DISPLAY_ROWS=()
  now=$(date '+%Y-%m-%d %H:%M:%S')
  elapsed=$(fmt_dur $(( $(date +%s) - START_TS )))

  cur_cols=$(cols)
  if (( cur_cols != LAST_COLS )); then
    LAST_COLS=$cur_cols
    draw_frame
  else
    configure_layout "$cur_cols"
  fi

  build_sorted_rows

  _row() { OUT+=$(printf '\033[%d;1H\033[K' "$1"); }

  # Row 2 — timestamp / elapsed
  _row $R_HEADER
  OUT+="  ${BOLD}${MINT}CAUSAL ASSURANCE RUN MONITOR${RESET} ${DIM}|${RESET} ${DIM}${now}${RESET} ${DIM}| elapsed${RESET} ${BOLD}${elapsed}${RESET}"
  OUT+="    [${BOLD}q${RESET}] quit [${BOLD}r${RESET}] ref [${BOLD}s${RESET}] sort=${CYAN}${SORT_MODES[$SORT_IDX]}${RESET} [${BOLD}v${RESET}] view=${CYAN}${VIEW_LABELS[$VIEW_IDX]}${RESET}"

  # Row 5 — summary
  _row $R_SUMMARY
  OUT+="  "
  OUT+="${GREEN}DONE${RESET}:${BOLD}$(printf '%2d' $g_completed)${RESET}  "
  OUT+="${YELLOW}RUN${RESET}:${BOLD}$(printf '%2d' $g_running)${RESET}  "
  OUT+="${RED}STALL${RESET}:${BOLD}$(printf '%2d' $g_stalled)${RESET}  "
  OUT+="${DIM}PEND${RESET}:${BOLD}$(printf '%2d' $g_pending)${RESET}  "
  OUT+="${MAGENTA}EMA${RESET}:${BOLD}${g_rate}${RESET} logs/s (${DIM}${g_rate_conf}${RESET})"

  # Row 6 — overall progress bar
  _row $R_PROGRESS
  local total_max=$(( TOTAL_RUNS * LOGS_PER_RUN ))
  local total_pct=0 total_color
  (( total_max > 0 )) && total_pct=$(( g_total_progress * 100 / total_max ))
  total_color=$(progress_color "$total_pct")
  OUT+="  ${total_color}total $(progress_bar "$g_total_progress" "$total_max" "$PBAR_W")${RESET}"
  OUT+="  ${total_color}${g_total_progress}/${total_max} logs${RESET}"

  # Rows 10-21 — table data
  local idx=0 ds mo va count em correct accuracy state sc ac bar row_key cell_txt cell_color acc_txt progress_txt
  for row_key in "${SORTED_ROWS[@]}"; do
      if row_visible_for_view "$row_key"; then
        DISPLAY_ROWS+=("$row_key")
      fi
  done

  for row_key in "${DISPLAY_ROWS[@]}"; do
      (( idx >= ${#ROW_KEYS[@]} )) && break
      IFS='|' read -r ds mo <<< "$row_key"
      _row $(( R_TABLE_START + idx * R_TABLE_PITCH ))
      OUT+="  ${BOLD}$(printf '%2d' $(( idx+1 )))${RESET}"
      OUT+=" $(printf '%-*s' "$DS_W" "$(trim "$ds" "$DS_W")")"
      OUT+=" $(printf '%-*s' "$MO_W" "$(trim "$mo" "$MO_W")")"
      for va in "${VARIANTS[@]}"; do
        IFS=$'\t' read -r count em correct accuracy state \
          <<< "${METRICS[${ds}|${mo}|${va}]:-0	?	0	0.0	pending}"
        ac=$(acc_col "${accuracy%%.*}")
        case "$state" in
          done)    sc="$GREEN"   ;;
          running) sc="$YELLOW"  ;;
          stalled) sc="$RED"     ;;
          overrun) sc="$MAGENTA" ;;
          *)       sc="$DIM"     ;;
        esac
        bar=$(mini_bar "$count" "$LOGS_PER_RUN" "$MBAR_W")

        cell_color="$DIM"
        acc_txt="${accuracy}%"
        [[ "$state" == "pending" ]] && acc_txt="--.-%"

        case "$state" in
          pending) cell_color="$DIM"     ;;
          stalled) cell_color="$RED"     ;;
          done)    cell_color="$ac"      ;;
          running) cell_color="$sc"      ;;
          overrun) cell_color="$MAGENTA" ;;
        esac

        if [[ "$state" == "pending" ]]; then
          progress_txt="PENDING"
        elif [[ "$state" == "done" ]]; then
          progress_txt="COMPLETE"
        else
          progress_txt=$(printf '%3d%%/%-3d' "$(( count * 100 / LOGS_PER_RUN ))" "$LOGS_PER_RUN")
        fi

        if [[ "$CELL_STYLE" == "compact" ]]; then
          cell_txt=$(printf '%s %-8s %5s' "$bar" "$progress_txt" "$acc_txt")
        elif [[ "$CELL_STYLE" == "mid" ]]; then
          cell_txt=$(printf '%s %-8s %5s' "$bar" "$progress_txt" "$acc_txt")
        else
          cell_txt=$(printf '%s %-8s %6s' "$bar" "$progress_txt" "$acc_txt")
        fi
        cell_txt="$(trim "$cell_txt" "$CELL_W")"
        OUT+="${CELL_SEP}${cell_color}$(printf '%-*s' "$CELL_W" "$cell_txt")${RESET}"
      done
      (( idx++ )) || true
  done

  # Clear any rows not used in current view to avoid stale table lines.
  while (( idx < ${#ROW_KEYS[@]} )); do
    _row $(( R_TABLE_START + idx * R_TABLE_PITCH ))
    (( idx++ )) || true
  done

  # Rows 24-26 — per-model summaries with trend
  local mi=0 mc ml mp ac2 arrow model_pct model_running model_stalled model_pending model_done model_overrun model_state model_color
  local runs_per_model=$(( ${#DATASETS[@]} * ${#VARIANTS[@]} * LOGS_PER_RUN ))
  for mo in "${MODELS[@]}"; do
    mc=0; ml=0
    model_running=0; model_stalled=0; model_pending=0; model_done=0; model_overrun=0
    for ds in "${DATASETS[@]}"; do
      for va in "${VARIANTS[@]}"; do
        IFS=$'\t' read -r count _ correct __ state \
          <<< "${METRICS[${ds}|${mo}|${va}]:-0	?	0	0.0	pending}"
        (( mc += correct )); (( ml += count ))
        case "$state" in
          running) (( model_running++ )) ;;
          stalled) (( model_stalled++ )) ;;
          done)    (( model_done++ )) ;;
          overrun) (( model_overrun++ )) ;;
          *)       (( model_pending++ )) ;;
        esac
      done
    done
    mp="0.0"
    (( ml > 0 )) && mp=$(python3 -c "print(f'{$mc/$ml*100:.1f}')")
    ac2=$(acc_col "${mp%%.*}")
    arrow=$(trend_arrow "model_${mo}" "$mp")
    model_pct=0
    (( runs_per_model > 0 )) && model_pct=$(( ml * 100 / runs_per_model ))

    if (( model_stalled > 0 )); then
      model_state="stalled"
      model_color="$RED"
    elif (( model_running > 0 )); then
      model_state="running"
      model_color="$YELLOW"
    elif (( model_pending > 0 )); then
      model_state="pending"
      model_color="$SKY"
    elif (( model_overrun > 0 )); then
      model_state="overrun"
      model_color="$MAGENTA"
    else
      model_state="done"
      model_color="$GREEN"
    fi

    _row $(( R_MODEL_START + mi ))
    OUT+="  ${model_color}$(printf '%-20s' "$mo")${RESET}"
    OUT+="  ${model_color}$(mini_bar "$ml" "$runs_per_model" 16)${RESET}"
    OUT+="  ${model_color}lines${RESET} ${BOLD}$(printf '%5d' $ml)${RESET}"
    OUT+="  ${model_color}correct${RESET} ${BOLD}$(printf '%4d' $mc)${RESET}"
    OUT+="  ${model_color}acc${RESET} ${ac2}${BOLD}$(printf '%5s' "${mp}%")${RESET}"
    OUT+=" [${arrow}]"
    OUT+="  ${model_color}progress${RESET} ${model_color}${BOLD}$(printf '%3d' "$model_pct")%%${RESET}"
    (( mi++ )) || true
  done

  # Park cursor
  OUT+=$(printf '\033[%d;1H' "$((R_MODEL_START + 2 * ${#MODELS[@]}))")

  # ── atomic write ─────────────────────────────────────────────────────────
  printf '%s' "$OUT"
}

# ── arg parsing ───────────────────────────────────────────────────────────────
usage() {
  printf 'Usage: %s [--logs-dir DIR] [--total-runs N] [--logs-per-run N] [--refresh SEC]\n' "$0"
}
while [[ $# -gt 0 ]]; do
  case "$1" in
    --logs-dir)     LOG_DIR="$2";         shift 2 ;;
    --total-runs)   TOTAL_RUNS="$2";      shift 2 ;;
    --logs-per-run) LOGS_PER_RUN="$2";   shift 2 ;;
    --refresh)      REFRESH_SECONDS="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; usage >&2; exit 1 ;;
  esac
done

if ! [[ "$SORT_IDX" =~ ^[0-9]+$ ]]; then
  SORT_IDX=0
fi
(( SORT_IDX < 0 || SORT_IDX >= ${#SORT_MODES[@]} )) && SORT_IDX=0

if ! [[ "$VIEW_IDX" =~ ^[0-9]+$ ]]; then
  VIEW_IDX=0
fi
(( VIEW_IDX < 0 || VIEW_IDX >= ${#VIEW_MODES[@]} )) && VIEW_IDX=0

# globals filled by collect_metrics
g_completed=0; g_running=0; g_pending=0; g_active=0; g_stalled=0
g_total_progress=0; g_em_correct=0; g_em_lines=0
g_rate="--"
g_rate_conf="warming"

draw_frame   # once — static skeleton, never redrawn

while true; do
  check_self_update
  collect_metrics   # one python3 call for all 48 files
  update_values     # buffer everything, single printf flush

  if read -rsn1 -t "$REFRESH_SECONDS" key < /dev/tty 2>/dev/null; then
    case "$key" in
      q|Q) break ;;
      r|R) continue ;;
      s|S) SORT_IDX=$(( (SORT_IDX + 1) % ${#SORT_MODES[@]} )) ;;
      v|V) VIEW_IDX=$(( (VIEW_IDX + 1) % ${#VIEW_MODES[@]} )) ;;
      '+') (( REFRESH_SECONDS++ )) ;;
      '-') (( REFRESH_SECONDS > 1 )) && (( REFRESH_SECONDS-- )) ;;
    esac
  fi
done