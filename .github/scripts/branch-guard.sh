#!/usr/bin/env bash
# Usage: branch-guard.sh <base-branch> <head-branch> <head-sha>
#
# Fails when a pull request does not follow the publishing order:
# changes enter through test, and promotions run test -> stage -> saas -> main.
# Expects origin/test, origin/stage, origin/saas and origin/main to be fetched.
set -euo pipefail

base=$1
head=$2
sha=$3

fail() {
    echo "::error::$*"
    exit 1
}

promotion_source() {
    case "$1" in
        stage) echo test ;;
        saas) echo stage ;;
        main) echo saas ;;
    esac
}

case "$base" in
    test)
        case "$head" in
            stage | saas | main | promote/*)
                fail "$head cannot be merged into test; branch from test instead" ;;
        esac
        leaked=$(comm -12 \
            <(git rev-list "$sha" ^origin/test | sort) \
            <(git rev-list origin/stage origin/saas origin/main ^origin/test | sort))
        if [ -n "$leaked" ]; then
            echo "Commits from stage, saas or main that are not on test:"
            git log --oneline --no-walk --max-count=20 $leaked
            fail "$head contains history from stage, saas or main; branch from test instead"
        fi
        ;;
    stage | saas | main)
        src=$(promotion_source "$base")
        if [ "$head" != "$src" ] && [ "$head" != "promote/$src-to-$base" ]; then
            fail "only $src is promoted into $base; open feature pull requests against test"
        fi
        ;;
esac

echo "$head -> $base follows the publishing order"
