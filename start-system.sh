#!/bin/bash

# AI Slide Generator - System Startup Script

echo "🚀 Starting AI Slide Generator System..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to check if port is in use
check_port() {
    if lsof -Pi :$1 -sTCP:LISTEN -t >/dev/null ; then
        echo -e "${YELLOW}Port $1 is already in use${NC}"
        return 1
    else
        return 0
    fi
}

# Start backend
echo -e "${BLUE}📍 Starting Flask Backend (Port 5000)...${NC}"
cd ai-slide-backend/src

if check_port 5000; then
    echo "Starting backend server..."
    python3 main.py &
    BACKEND_PID=$!
    echo -e "${GREEN}✅ Backend started with PID: $BACKEND_PID${NC}"
else
    echo -e "${RED}❌ Backend port 5000 is already in use${NC}"
    exit 1
fi

# Wait for backend to start
sleep 3

# Test backend health
echo -e "${BLUE}🔍 Testing backend health...${NC}"
if curl -s http://localhost:5000/api/health > /dev/null; then
    echo -e "${GREEN}✅ Backend is healthy${NC}"
else
    echo -e "${RED}❌ Backend health check failed${NC}"
fi

# Start frontend
echo -e "${BLUE}🎨 Starting React Frontend (Port 5173)...${NC}"
cd ../../ai-slide-generator

if check_port 5173; then
    echo "Starting frontend server..."
    pnpm run dev --host &
    FRONTEND_PID=$!
    echo -e "${GREEN}✅ Frontend started with PID: $FRONTEND_PID${NC}"
else
    echo -e "${YELLOW}⚠️  Frontend port 5173 is already in use${NC}"
fi

# Wait for frontend to start
sleep 5

# Test frontend
echo -e "${BLUE}🔍 Testing frontend accessibility...${NC}"
if curl -s -I http://localhost:5173 | grep -q "200 OK"; then
    echo -e "${GREEN}✅ Frontend is accessible${NC}"
else
    echo -e "${RED}❌ Frontend accessibility check failed${NC}"
fi

echo ""
echo -e "${GREEN}🎉 AI Slide Generator System Started Successfully!${NC}"
echo ""
echo -e "${BLUE}📍 Backend API:${NC} http://localhost:5000"
echo -e "${BLUE}🎨 Frontend UI:${NC} http://localhost:5173"
echo ""
echo -e "${YELLOW}📋 Quick Test Commands:${NC}"
echo "curl -X GET http://localhost:5000/api/health"
echo "curl -X GET http://localhost:5000/api/slides/models"
echo ""
echo -e "${YELLOW}🛑 To stop the system:${NC}"
echo "kill $BACKEND_PID $FRONTEND_PID"
echo ""
echo -e "${GREEN}✨ Ready to generate amazing presentations!${NC}"

# Keep script running to maintain processes
wait