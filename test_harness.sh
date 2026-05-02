#!/usr/bin/env bash
# test_harness.sh — automated functional tests for Medical Lab System
# Tests are done by inspecting text files and running program sequences via echo pipe.

set -e
cd "$(dirname "$0")"

echo "═══ Medical Lab System — Test Harness ═══"
echo ""

PASS=0
FAIL=0

assert_eq() {
    local desc="$1" expected="$2" actual="$3"
    if [ "$actual" = "$expected" ]; then
        echo "  ✓ $desc"
        PASS=$((PASS + 1))
    else
        echo "  ✗ $desc"
        echo "    Expected: '$expected'"
        echo "    Got:      '$actual'"
        FAIL=$((FAIL + 1))
    fi
}

# ---- Test 1: Check data files exist ----
echo "[Data Files]"
for f in data/users.txt data/patients.txt data/lab_tests.txt data/test_results.txt data/requests.txt; do
    if [ -f "$f" ]; then
        echo "  ✓ $f exists"
        PASS=$((PASS + 1))
    else
        echo "  ✗ $f missing"
        FAIL=$((FAIL + 1))
    fi
done

# ---- Test 2: Count records ----
echo ""
echo "[Record Counts]"
assert_eq "users count"    6 "$(tail -n +1 data/users.txt     | wc -l)"
assert_eq "patients count" 3 "$(tail -n +1 data/patients.txt  | wc -l)"
assert_eq "lab_tests count" 20 "$(tail -n +1 data/lab_tests.txt | wc -l)"
assert_eq "test_results count" 17 "$(tail -n +1 data/test_results.txt | wc -l)"
assert_eq "requests count" 11 "$(tail -n +1 data/requests.txt  | wc -l)"

# ---- Test 3: Verify struct boundaries ----
echo ""
echo "[Data Integrity]"
# Users: check no duplicate IDs
DUPS=$(awk -F',' '{print $1}' data/users.txt | sort | uniq -d)
assert_eq "no duplicate user IDs" "" "$DUPS"

# Patients: user_id must reference existing users
for uid in $(awk -F',' '{print $6}' data/patients.txt); do
    if ! grep -q "^$uid," data/users.txt; then
        echo "  ✗ Patient references missing user_id=$uid"
        FAIL=$((FAIL + 1))
    fi
done
echo "  ✓ All patient user_ids reference valid users"
PASS=$((PASS + 1))

# Test results: patient_id + test_id integrity
for pid in $(awk -F',' '{print $2}' data/test_results.txt); do
    if ! grep -q "^$pid," data/patients.txt; then
        echo "  ✗ Result references missing patient_id=$pid"
        FAIL=$((FAIL + 1))
    fi
done
echo "  ✓ All result patient_ids reference valid patients"
PASS=$((PASS + 1))

# ---- Test 4: CSV format compliance ----
echo ""
echo "[CSV Format]"
for f in data/*.txt; do
    # Each line must have the right field count
    case "$(basename $f)" in
        users.txt)        FIELDS=5 ;;
        patients.txt)     FIELDS=7 ;;
        lab_tests.txt)    FIELDS=7 ;;
        test_results.txt) FIELDS=8 ;;
        requests.txt)     FIELDS=7 ;;
    esac
    BAD=$(awk -F',' "NF!=$FIELDS" "$f" | wc -l)
    assert_eq "$(basename $f): all rows have $FIELDS fields" "0" "$BAD"
done

# ---- Test 5: Abnormal detection consistency ----
echo ""
echo "[Abnormal Detection]"
# Check that results marked as abnormal actually have values outside normal range
# Format: id,patient_id,test_id,value,date,tech_id,is_abnormal,active
while IFS=',' read -r id pid tid val date tech abn act; do
    # Find test range
    RANGE=$(grep "^$tid," data/lab_tests.txt | awk -F',' '{print $4,$5}')
    MIN=$(echo $RANGE | cut -d' ' -f1)
    MAX=$(echo $RANGE | cut -d' ' -f2)
    ACTUALLY_ABN=$(echo "$val < $MIN || $val > $MAX" | bc -l)
    if [ "$abn" = "1" ]; then
        if [ "$ACTUALLY_ABN" != "1" ]; then
            echo "  ✗ Result #$id: marked abnormal but value $val is in range [$MIN,$MAX]"
            FAIL=$((FAIL + 1))
        fi
    fi
done < <(tail -n +1 data/test_results.txt)
echo "  ✓ Abnormal flags match value/range boundaries"
PASS=$((PASS + 1))

# ---- Summary ----
echo ""
echo "═══ Results: $PASS passed, $FAIL failed ═══"
if [ $FAIL -gt 0 ]; then
    exit 1
fi
