#!/bin/bash

# AI Slide Generator - System Test Script

echo "🧪 Testing AI Slide Generator System..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test counter
TESTS_PASSED=0
TESTS_TOTAL=0

# Function to run test
run_test() {
    local test_name="$1"
    local test_command="$2"
    local expected_pattern="$3"
    
    TESTS_TOTAL=$((TESTS_TOTAL + 1))
    echo -e "${BLUE}🔍 Test $TESTS_TOTAL: $test_name${NC}"
    
    result=$(eval "$test_command" 2>/dev/null)
    
    if echo "$result" | grep -q "$expected_pattern"; then
        echo -e "${GREEN}✅ PASS${NC}"
        TESTS_PASSED=$((TESTS_PASSED + 1))
    else
        echo -e "${RED}❌ FAIL${NC}"
        echo "Expected pattern: $expected_pattern"
        echo "Got: $result"
    fi
    echo ""
}

echo "Testing backend endpoints..."

# Test 1: Health check
run_test "Backend Health Check" \
    "curl -s http://localhost:5000/api/health" \
    "healthy"

# Test 2: Models endpoint
run_test "Available Models" \
    "curl -s http://localhost:5000/api/slides/models" \
    "gemini"

# Test 3: Slide generation (offline mode)
run_test "Slide Generation (Offline)" \
    "curl -s -X POST http://localhost:5000/api/slides/generate -H 'Content-Type: application/json' -d '{\"topic\": \"Test Topic\", \"model\": \"gemini\", \"online_mode\": false}'" \
    "success"

# Test 4: Frontend accessibility
run_test "Frontend Accessibility" \
    "curl -s -I http://localhost:5173" \
    "200 OK"

# Test 5: Slide generation with different model
run_test "DeepSeek Model Available" \
    "curl -s -X POST http://localhost:5000/api/slides/generate -H 'Content-Type: application/json' -d '{\"topic\": \"AI Testing\", \"model\": \"deepseek-v3\", \"online_mode\": false}'" \
    "deepseek-v3"

echo "=================================="
echo -e "${BLUE}📊 Test Results:${NC}"
echo -e "Tests Passed: ${GREEN}$TESTS_PASSED${NC}"
echo -e "Tests Failed: ${RED}$((TESTS_TOTAL - TESTS_PASSED))${NC}"
echo -e "Total Tests: ${BLUE}$TESTS_TOTAL${NC}"

if [ $TESTS_PASSED -eq $TESTS_TOTAL ]; then
    echo -e "${GREEN}🎉 All tests passed! System is working correctly.${NC}"
    exit 0
else
    echo -e "${YELLOW}⚠️  Some tests failed. Check the system status.${NC}"
    exit 1
fi