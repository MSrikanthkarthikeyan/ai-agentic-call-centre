# 🎯 Project Zero-Cost: Agentic AI Call Center

[![Deploy to Azure](https://github.com/yourusername/callcentre/actions/workflows/deploy.yml/badge.svg)](https://github.com/yourusername/callcentre/actions/workflows/deploy.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **A production-ready, voice-enabled AI call center running on 100% free-tier services** 🎉

Built with **Gemini 2.5 Flash Native Audio**, **LiveKit Cloud**, and **Azure Container Apps** — achieving enterprise-grade conversational AI at zero infrastructure cost.

---

## 🏗️ Architecture

```mermaid
graph LR
    A[Caller] -->|WebRTC Audio| B[LiveKit Cloud]
    B -->|Audio Stream| C[Azure Container Apps]
    C -->|Agent Worker| D[Gemini 2.5 Flash]
    D -->|Tool Calls| E[Mock Database]
    D -->|Response Audio| B
    B -->|Audio| A
    
    style C fill:#0078D4
    style D fill:#4285F4
    style B fill:#00A4EF
```

### Agentic Skills

| Skill | Responsibility | Implementation |
|-------|---------------|----------------|
| **👂 Listener** | Bidirectional audio ingestion | LiveKit WebRTC audio streaming |
| **🧠 Architect** | Reasoning & decision-making | Gemini 2.5 Flash with function calling |
| **👮 Supervisor** | Escalation & quality control | Confidence monitoring + keyword detection |
| **🚀 Operations** | Deployment & scaling | Azure Container Apps (scale-to-zero) |

---

## ✨ Features

- ✅ **Real-Time Voice Conversations** - Low-latency audio processing (<2s response time)
- ✅ **AI-Powered Reasoning** - Gemini 2.5 Flash with multimodal audio understanding
- ✅ **Tool Calling** - Query customer database, check orders, create tickets
- ✅ **Smart Escalation** - Automatic handoff when confidence drops or "human" keyword detected
- ✅ **Zero Infrastructure Cost** - 100% free-tier deployment
- ✅ **Auto-Scaling** - Scales to zero when idle, provisions on demand
- ✅ **CI/CD Pipeline** - Automated deployment via GitHub Actions

---

## 💰 Cost Breakdown

| Service | Free Tier | Usage Estimate | Monthly Cost |
|---------|-----------|----------------|--------------|
| **Gemini API** | ~1,500 requests/day | ~500 calls @ 10min each | **$0.00** |
| **LiveKit Cloud** | 10,000 participant minutes | ~500 calls (2 participants × 10min) | **$0.00** |
| **Azure Container Apps** | 180k vCPU-sec, 360k GiB-sec, 2M requests | Scale-to-zero when idle | **$0.00** |
| **GitHub Actions** | 2,000 CI/CD minutes | ~5 deployments/month | **$0.00** |
| **Total** | | | **$0.00** ✅ |

---

## 🚀 5-Minute Quickstart (Local Testing)

### Prerequisites

- **Python 3.10+** installed
- **LiveKit Cloud account** (free tier) - [Sign up here](https://cloud.livekit.io)
- **Gemini API key** (provided: `AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU`)

### Step 1: Clone & Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd callcentre

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials (already provided)
# LIVEKIT_URL=wss://callcentre-xlv6nsee.livekit.cloud
# LIVEKIT_API_KEY=APIYYFrijAdhXxr
# LIVEKIT_API_SECRET=oEeHawuv1ySuv6peJ0WQ50BqAm2pbobTxkHaeINJBA6A
# GEMINI_API_KEY=AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU
```

### Step 3: Run Agent Locally

```bash
# Start the LiveKit agent worker
python agent.py dev
```

**Expected output:**
```
INFO:__main__:Mock database loaded successfully
INFO:__main__:✅ All environment variables present
INFO:__main__:🔗 LiveKit URL: wss://callcentre-xlv6nsee.livekit.cloud
INFO:livekit.agents:🚀 Agent worker starting for room: ...
INFO:__main__:💬 Sending initial greeting...
INFO:__main__:✅ Agent is now active and listening
```

### Step 4: Test with LiveKit Playground

1. Go to [LiveKit Cloud Console](https://cloud.livekit.io)
2. Navigate to **Your Project** → **Playground**
3. Create a new room (any name)
4. Join the room as a participant
5. The agent will auto-join and greet you!

**Try these test scenarios:**

```
🗣️ "What's the status of order ORD10001?"
   → Agent queries mock DB and responds with shipping details

🗣️ "Can you look up customer CUST002?"
   → Agent returns Bob Smith's account information

🗣️ "I want to speak to a human"
   → Agent creates support ticket and triggers escalation

🗣️ "What's the weather today?"
   → Agent politely declines (out of scope) or escalates
```

---

## ☁️ Azure Deployment

### Option 1: Automated CI/CD (Recommended)

#### Setup GitHub Secrets

1. **Create Azure Service Principal:**

```bash
az ad sp create-for-rbac \
  --name "callcentre-deploy" \
  --role contributor \
  --scopes /subscriptions/<YOUR_SUBSCRIPTION_ID>/resourceGroups/callcentre-rg \
  --sdk-auth
```

2. **Add GitHub Secrets** (Settings → Secrets → Actions):

- `AZURE_CREDENTIALS` - JSON output from above command
- `GEMINI_API_KEY` - `AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU`
- `LIVEKIT_URL` - `wss://callcentre-xlv6nsee.livekit.cloud`
- `LIVEKIT_API_KEY` - `APIYYFrijAdhXxr`
- `LIVEKIT_API_SECRET` - `oEeHawuv1ySuv6peJ0WQ50BqAm2pbobTxkHaeINJBA6A`

3. **Deploy:**

```bash
git add .
git commit -m "Initial deployment"
git push origin main
```

The GitHub Actions workflow will automatically:
- Build Docker image
- Push to GitHub Container Registry
- Deploy to Azure Container Apps
- Configure environment variables

---

### Option 2: Manual Deployment

```bash
# Set environment variables
export GEMINI_API_KEY="AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU"
export LIVEKIT_URL="wss://callcentre-xlv6nsee.livekit.cloud"
export LIVEKIT_API_KEY="APIYYFrijAdhXxr"
export LIVEKIT_API_SECRET="oEeHawuv1ySuv6peJ0WQ50BqAm2pbobTxkHaeINJBA6A"

# Login to Azure
az login

# Run deployment script
chmod +x azure_deploy.sh
./azure_deploy.sh
```

---

## 🧪 Testing Guide

### Local Testing

```bash
# Test individual functions
python -c "
from agent import MOCK_DB
import json
print(json.dumps(MOCK_DB['customers']['CUST001'], indent=2))
"
```

### End-to-End Testing

1. **Start agent** (locally or on Azure)
2. **Join LiveKit room** via Cloud Console Playground
3. **Run test scenarios**:

| Test | User Input | Expected Agent Behavior |
|------|-----------|------------------------|
| Order Lookup | "Check order ORD10001" | Returns shipping status + tracking |
| Customer Info | "Look up CUST003" | Returns Carol Martinez details |
| Escalation - Explicit | "I need a manager" | Creates ticket, provides ticket ID |
| Escalation - Keyword | "Let me talk to a human" | Triggers handoff immediately |
| Out of Scope | "Tell me a joke" | Politely declines or escalates |

---

## 📊 Mock Database Structure

The system includes a realistic JSON database with:

- **4 Customers:** Premium and Standard tiers with account history
- **5 Orders:** Various statuses (Shipped, Processing, Delivered, Cancelled, Pending)

**Sample data:**

```json
{
  "customers": {
    "CUST001": {
      "name": "Alice Johnson",
      "tier": "Premium",
      "total_orders": 24
    }
  },
  "orders": {
    "ORD10001": {
      "status": "Shipped",
      "tracking_number": "TRK123456789",
      "estimated_delivery": "2026-01-18"
    }
  }
}
```

View full database: [`mock_database.json`](./mock_database.json)

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `GEMINI_API_KEY` | Google Gemini API key | `AIzaSy...` |
| `LIVEKIT_URL` | LiveKit Cloud WebSocket URL | `wss://project.livekit.cloud` |
| `LIVEKIT_API_KEY` | LiveKit API key | `API...` |
| `LIVEKIT_API_SECRET` | LiveKit API secret | `oEe...` |

### Agent Customization

Edit `agent.py` to customize:

- **System Prompt:** Line 125 - Change personality/tone
- **Voice:** Line 122 - Options: `Puck`, `Charon`, `Kore`, `Fenrir`, `Aoede`
- **Temperature:** Line 123 - Range 0.0-1.0 (higher = more creative)
- **Tools:** Lines 33-102 - Add/modify function tools

---

## 🐛 Troubleshooting

### Agent doesn't start

```bash
# Check environment variables
python -c "import os; print(os.getenv('LIVEKIT_URL'))"

# Verify LiveKit credentials
curl -I https://callcentre-xlv6nsee.livekit.cloud
```

### Agent joins but doesn't speak

- Check Gemini API key validity
- Verify microphone permissions in browser
- Check LiveKit Cloud Console for error logs

### Docker build fails

```bash
# Test build locally
docker build -t callcentre-test .

# Check for missing files
ls -la agent.py mock_database.json requirements.txt
```

### Azure deployment fails

```bash
# Verify Azure CLI login
az account show

# Check resource group exists
az group show --name callcentre-rg

# View container app logs
az containerapp logs show \
  --name callcentre-agent \
  --resource-group callcentre-rg \
  --tail 50
```

---

## 📚 Project Structure

```
callcentre/
├── agent.py                    # Main LiveKit agent worker
├── mock_database.json          # Customer & order data
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Multi-stage container build
├── azure_deploy.sh             # Azure deployment script
├── .env                        # Environment variables (local)
├── .env.example                # Template for .env
├── .gitignore                  # Git exclusions
├── .github/
│   └── workflows/
│       └── deploy.yml          # CI/CD pipeline
└── README.md                   # This file
```

---

## 🚦 Free Tier Limits

### When You'll Hit Limits

**LiveKit Cloud (10,000 participant minutes/month):**
- **500 calls** @ 10 minutes each (2 participants: agent + caller)
- **1,000 calls** @ 5 minutes each
- **Mitigation:** Upgrade to LiveKit paid tier ($0.0009/min = ~$9 for 10k extra minutes)

**Azure Container Apps (180k vCPU-sec/month):**
- **50 hours** of runtime @ 0.5 vCPU
- **Mitigation:** Scale to zero when idle (automatic)

**Gemini API (~1,500 requests/day):**
- **45,000 requests/month** (far exceeds typical call center usage)
- **Mitigation:** Upgrade to Gemini Pro if needed

---

## 🤝 Contributing

Contributions welcome! To extend the system:

1. **Add new tools:** Create functions in `agent.py` with `@llm.ai_callable` decorator
2. **Expand database:** Add entries to `mock_database.json`
3. **Customize voice:** Change `voice` parameter in `RealtimeModel` initialization
4. **Integrate real database:** Replace JSON with PostgreSQL/MongoDB queries

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file

---

## 🙏 Acknowledgments

- **LiveKit** - Open-source WebRTC infrastructure
- **Google Gemini** - Multimodal AI reasoning
- **Azure** - Serverless container hosting

---

## 📞 Support

For issues or questions:

1. Check [Troubleshooting](#-troubleshooting) section
2. Review [LiveKit Docs](https://docs.livekit.io)
3. Review [Gemini API Docs](https://ai.google.dev/docs)
4. Open a GitHub issue

---

**Built with ❤️ for zero-cost innovation** | **Total Cost: $0.00/month** 💰
