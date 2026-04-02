# auto-sync.sh — 龙虾记忆同步脚本
# 功能：工作记忆持久化 + 变更自动提交
# 触发：每次会话结束 / 重要操作后 / cron定时
# 路径：~/.openclaw/workspace/scripts/auto-sync.sh

WORKSPACE="${USERPROFILE:-$HOME}/.openclaw/workspace"
LOG_DIR="$WORKSPACE/memory/sessions"
GIT_DIR="$WORKSPACE/.git"
SCRIPT_DIR="$WORKSPACE/scripts"
mkdir -p "$LOG_DIR" "$SCRIPT_DIR"

TIMESTAMP=$(date "+%Y-%m-%d %H:%M GMT+8")
SESSION_LOG="$LOG_DIR/$(date "+%Y-%m-%d").md"

# ─── 1. 写入本次会话摘要 ───
append_session_log() {
    local summary="$1"
    {
        echo "## 会话 $(date '+%Y-%m-%d %H:%M')"
        echo ""
        echo "$summary"
        echo ""
        echo "---"
    } >> "$SESSION_LOG"
}

# ─── 2. 变更文件检查 ───
check_changes() {
    if [ ! -d "$GIT_DIR" ]; then
        echo "[WARN] 不是 Git 仓库，跳过版本控制"
        return 1
    fi
    cd "$WORKSPACE"
    if git diff --quiet && git diff --cached --quiet; then
        echo "[INFO] 无变更要提交"
        return 1
    fi
    return 0
}

# ─── 3. 自动提交 ───
auto_commit() {
    cd "$WORKSPACE"
    local msg="${1:-"auto-sync $(date '+%Y-%m-%d %H:%M')"}"
    git add -A
    git commit -m "$msg" 2>&1
    echo "[COMMIT] $msg"
}

# ─── 4. Git 推送（如果配置了远程） ───
auto_push() {
    cd "$WORKSPACE"
    local remote=$(git remote -v 2>/dev/null | head -1 | awk '{print $2}')
    if [ -n "$remote" ]; then
        git push origin master 2>&1 || git push origin main 2>&1
        echo "[PUSH] 已推送到远程"
    fi
}

# ─── 5. 主流程 ───
main() {
    local mode="${1:-check}"
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] === Auto Sync 开始 ==="

    case "$mode" in
        commit)
            # 仅提交当前变更
            check_changes && auto_commit
            ;;
        sync)
            # 完整同步：添加会话记录 + 提交 + 推送
            check_changes && auto_commit && auto_push
            ;;
        push)
            # 仅推送
            auto_push
            ;;
        *)
            echo "用法: auto-sync.sh [commit|sync|push]"
            ;;
    esac

    echo "[$(date '+%Y-%m-%d %H:%M:%S')] === Auto Sync 结束 ==="
}

# ─── 直接运行 ───
main "$@"
