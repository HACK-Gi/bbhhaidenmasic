#!/bin/bash

# =====================
# AIDEN | Music Bot
# Start Script
# =====================

# បញ្ឈប់ភ្លាមៗបើមានកំហុស
set -e

# ផ្លូវឯកសារ (កែតាមទីតាំងពិតរបស់អ្នក)
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR"

# ពណ៌សម្រាប់សារ
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}🎵 AIDEN | Music Bot - Starting...${NC}"

# ពិនិត្យថាមាន .env ដែរឬទេ
if [ ! -f ".env" ]; then
    echo -e "${RED}❌ រកមិនឃើញឯកសារ .env!${NC}"
    echo "សូមបង្កើត .env ដោយដាក់ API_ID, API_HASH, BOT_TOKEN, ASSISTANT_SESSION"
    exit 1
fi

# បង្កើត virtual environment បើមិនទាន់មាន
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}📦 បង្កើត virtual environment...${NC}"
    python3 -m venv venv
fi

# ដំណើរការ virtual environment
source venv/bin/activate

# ដំឡើង dependencies បើចាំបាច់
echo -e "${YELLOW}📦 ពិនិត្យ dependencies...${NC}"
pip install -r requirements.txt -q

# សារបញ្ជាក់ថាចាប់ផ្ដើម bot
echo -e "${GREEN}✅ ចាប់ផ្ដើម Bot...${NC}"
echo ""

# ចាប់ផ្ដើម Bot និងបង្ហាញ log
python main.py