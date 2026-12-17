#!/usr/bin/env bash
# Usage: branch-guard.sh <base-branch> <head-branch> <head-sha> <base-repo> <head-repo>
#
# Fails when a pull request does not follow the publishing order:
# changes enter through test, and promotions run test -> stage -> saas -> main
# from branches of this repository, leaving the target identical to the source.
# Expects origin/test, origin/stage, origin/saas and origin/main to be fetched.
set -euo pipefail

base=$1
head=$2
sha=$3
base_repo=$4
head_repo=$5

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
        if [ "$head_repo" = "$base_repo" ]; then
            case "$head" in
                stage | saas | main | promote/*)
                    fail "$head cannot be merged into test; branch from test instead" ;;
            esac
        fi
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
        if [ "$head_repo" != "$base_repo" ]; then
            fail "promotions into $base must come from $base_repo, not $head_repo"
        fi
        if [ "$head" != "$src" ] && [ "$head" != "promote/$src-to-$base" ]; then
            fail "only $src is promoted into $base; open feature pull requests against test"
        fi
        if ! merged=$(git merge-tree --write-tree "origin/$base" "$sha"); then
            fail "$head conflicts with $base; run the promote workflow for $src-to-$base"
        fi
        if [ "$merged" != "$(git rev-parse "$sha^{tree}")" ]; then
            echo "Files on $base that would differ from $head after merging:"
            git diff --name-only "$sha" "$merged"
            fail "merging would keep changes made directly on $base; run the promote workflow for $src-to-$base"
        fi
        ;;
esac

echo "$head -> $base follows the publishing order"
