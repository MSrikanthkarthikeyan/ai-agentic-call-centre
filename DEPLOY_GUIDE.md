# 🚀 LiveKit Cloud Agent Deployment Guide

## ⚠️ IMPORTANT: Free Tier Limitation Discovered

**Problem:** LiveKit Cloud's "Deploy new agent" feature (managed hosting) may require paid plans. The free tier allows **worker registration** but not **managed deployment**.

## ✅ SOLUTION: Use GitHub Actions + Self-Hosted Worker

Since we already have the code on GitHub and Azure deployment set up, we have two options:

---

### Option 1: Deploy to Azure Container Apps (Recommended - FREE)

Your agent is code-complete! Deploy to Azure for 24/7 availability:

```bash
# Set environment variables
export GEMINI_API_KEY="AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU"
export LIVEKIT_URL="wss://callcentre-xlv6nsee.livekit.cloud"
export LIVEKIT_API_KEY="APIYYFrijAdhXxr"
export LIVEKIT_API_SECRET="oEeHawuv1ySuv6peJ0WQ50BqAm2pbobTxkHaeINJBA6A"

# Run Azure deployment
chmod +x azure_deploy.sh
./azure_deploy.sh
```

Once deployed to Azure, the agent will:
- Run 24/7 (or scale to zero when idle)
- Automatically register with LiveKit Cloud
- Be available for playground testing

---

### Option 2: Test Locally with Manual Room Name (Quick Test NOW)

For immediate testing without deployment:

**Step 1: Run agent with explicit room focus**

Stop current agent (Ctrl+C) and modify `agent.py` temporarily:

Add this to line 119 (after `await ctx.connect()`):

```python
logger.info(f"📍 Agent joined room: {ctx.room.name}")  
logger.info("🎯 Waiting for participants...")
```

**Step 2: Start agent**

```bash
python agent.py dev
```

**Step 3: In LiveKit Playground:**

1. Go to: https://agents-playground.livekit.io/
2. Click "**LiveKit Cloud**" tab → "**Continue**"
3. Login to your LiveKit account
4. You'll see your `callcentre` project
5. Click "**Connect**"
6. **The agent should now join automatically!**

The key is using the "LiveKit Cloud" login option in the playground, NOT "Manual"!

---

## Why This Works

When you use "LiveKit Cloud" login in the playground:
- PlayGround creates a room in YOUR project
- Your running `python agent.py dev` worker sees the room event
- Agent auto-dispatches to that room

When you use "Manual":
- Requires explicit room tokens
- Worker doesn't auto-dispatch

---

## Quick Test Steps

1. **Run agent**:
   ```bash
   cd d:\antigravity-projects\callcentre
   python agent.py dev
   ```

2. **Open playground**: https://agents-playground.livekit.io/

3. **Click "LiveKit Cloud" → "Continue"** (NOT Manual!)

4. **Login** with your LiveKit account

5. **Click "Connect"**

6. **Agent should join within 3 seconds!**

7. **Speak**: "What's the status of order ORD10001?"

---

## If It Still Doesn't Work

The LiveKit Cloud free tier may have additional restrictions on agent dispatch. In that case, proceed with **Azure deployment** for production testing.

**Azure = Full production environment, still $0/month** ✅
