#!/bin/bash
# Azure Container Apps Deployment Script for Project Zero-Cost
# This script provisions all resources in Azure Free Tier

set -e

# Color output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Project Zero-Cost: Azure Deployment${NC}"
echo -e "${GREEN}========================================${NC}"

# Configuration
RESOURCE_GROUP="${RESOURCE_GROUP:-callcentre-rg}"
LOCATION="${LOCATION:-eastus}"
ENVIRONMENT="${ENVIRONMENT:-callcentre-env}"
APP_NAME="${APP_NAME:-callcentre-agent}"
CONTAINER_IMAGE="${CONTAINER_IMAGE:-ghcr.io/yourusername/callcentre:latest}"

# Validate environment variables
if [ -z "$GEMINI_API_KEY" ]; then
    echo -e "${RED}ERROR: GEMINI_API_KEY not set${NC}"
    exit 1
fi

if [ -z "$LIVEKIT_URL" ]; then
    echo -e "${RED}ERROR: LIVEKIT_URL not set${NC}"
    exit 1
fi

if [ -z "$LIVEKIT_API_KEY" ]; then
    echo -e "${RED}ERROR: LIVEKIT_API_KEY not set${NC}"
    exit 1
fi

if [ -z "$LIVEKIT_API_SECRET" ]; then
    echo -e "${RED}ERROR: LIVEKIT_API_SECRET not set${NC}"
    exit 1
fi

echo -e "${YELLOW}Configuration:${NC}"
echo "  Resource Group: $RESOURCE_GROUP"
echo "  Location: $LOCATION"
echo "  Environment: $ENVIRONMENT"
echo "  App Name: $APP_NAME"
echo "  Container Image: $CONTAINER_IMAGE"
echo ""

# Check Azure CLI authentication
echo -e "${YELLOW}Checking Azure CLI authentication...${NC}"
if ! az account show &>/dev/null; then
    echo -e "${RED}Not logged in to Azure. Running 'az login'...${NC}"
    az login
fi

SUBSCRIPTION=$(az account show --query name -o tsv)
echo -e "${GREEN}✓ Logged in to subscription: $SUBSCRIPTION${NC}"
echo ""

# Create resource group
echo -e "${YELLOW}Creating resource group...${NC}"
if az group show --name "$RESOURCE_GROUP" &>/dev/null; then
    echo -e "${GREEN}✓ Resource group already exists${NC}"
else
    az group create \
        --name "$RESOURCE_GROUP" \
        --location "$LOCATION" \
        --output none
    echo -e "${GREEN}✓ Resource group created${NC}"
fi
echo ""

# Create Container Apps environment
echo -e "${YELLOW}Creating Container Apps environment...${NC}"
if az containerapp env show --name "$ENVIRONMENT" --resource-group "$RESOURCE_GROUP" &>/dev/null; then
    echo -e "${GREEN}✓ Environment already exists${NC}"
else
    az containerapp env create \
        --name "$ENVIRONMENT" \
        --resource-group "$RESOURCE_GROUP" \
        --location "$LOCATION" \
        --output none
    echo -e "${GREEN}✓ Environment created${NC}"
fi
echo ""

# Deploy container app
echo -e "${YELLOW}Deploying container app...${NC}"
if az containerapp show --name "$APP_NAME" --resource-group "$RESOURCE_GROUP" &>/dev/null; then
    echo -e "${YELLOW}App exists, updating...${NC}"
    az containerapp update \
        --name "$APP_NAME" \
        --resource-group "$RESOURCE_GROUP" \
        --image "$CONTAINER_IMAGE" \
        --set-env-vars \
            "GEMINI_API_KEY=$GEMINI_API_KEY" \
            "LIVEKIT_URL=$LIVEKIT_URL" \
            "LIVEKIT_API_KEY=$LIVEKIT_API_KEY" \
            "LIVEKIT_API_SECRET=$LIVEKIT_API_SECRET" \
        --output none
    echo -e "${GREEN}✓ App updated${NC}"
else
    az containerapp create \
        --name "$APP_NAME" \
        --resource-group "$RESOURCE_GROUP" \
        --environment "$ENVIRONMENT" \
        --image "$CONTAINER_IMAGE" \
        --target-port 8080 \
        --ingress external \
        --min-replicas 0 \
        --max-replicas 1 \
        --cpu 0.5 \
        --memory 1.0Gi \
        --env-vars \
            "GEMINI_API_KEY=$GEMINI_API_KEY" \
            "LIVEKIT_URL=$LIVEKIT_URL" \
            "LIVEKIT_API_KEY=$LIVEKIT_API_KEY" \
            "LIVEKIT_API_SECRET=$LIVEKIT_API_SECRET" \
        --output none
    echo -e "${GREEN}✓ App created${NC}"
fi
echo ""

# Get app URL
APP_URL=$(az containerapp show \
    --name "$APP_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --query properties.configuration.ingress.fqdn \
    -o tsv)

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}Deployment Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo -e "App URL: https://$APP_URL"
echo -e "${YELLOW}Note: The agent is a LiveKit worker and doesn't serve HTTP traffic.${NC}"
echo -e "${YELLOW}Test it via LiveKit Cloud Console.${NC}"
echo ""
