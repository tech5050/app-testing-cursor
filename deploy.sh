#!/bin/bash

# 🚀 Netlify Deployment Script for Portfolio Website
# This script automates the deployment process to Netlify

echo "🎨 Portfolio Website Deployment to Netlify"
echo "=========================================="

# Check if Netlify CLI is installed
if ! command -v netlify &> /dev/null; then
    echo "❌ Netlify CLI not found. Installing..."
    npm install -g netlify-cli
else
    echo "✅ Netlify CLI is installed"
fi

# Check if user is logged in
echo "🔐 Checking authentication status..."
if ! netlify status &> /dev/null; then
    echo "⚠️  Not authenticated. Please login first:"
    echo "   netlify login"
    echo ""
    echo "After login, run this script again."
    exit 1
fi

echo "✅ Authenticated with Netlify"

# Check if site is already linked
if [ -f ".netlify/state.json" ]; then
    echo "🔗 Site is already linked to Netlify"
    echo "Deploying to production..."
    netlify deploy --prod --message "Portfolio website update $(date)"
else
    echo "🆕 Creating new site on Netlify..."
    echo "This will create a new site and link it to your project."
    echo ""
    
    # Deploy to preview first
    echo "🚀 Deploying to preview..."
    netlify deploy --message "Initial portfolio website deployment"
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Preview deployment successful!"
        echo "🌐 Your preview URL is above"
        echo ""
        
        # Ask if user wants to deploy to production
        read -p "🚀 Deploy to production? (y/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "🚀 Deploying to production..."
            netlify deploy --prod --message "Portfolio website production deployment"
        else
            echo "ℹ️  Preview deployment completed. Deploy to production later with:"
            echo "   netlify deploy --prod"
        fi
    else
        echo "❌ Deployment failed. Check the error messages above."
        exit 1
    fi
fi

echo ""
echo "🎉 Deployment process completed!"
echo ""
echo "📋 Next steps:"
echo "   1. Visit your deployed site"
echo "   2. Test all functionality"
echo "   3. Configure custom domain (optional)"
echo "   4. Set up form handling (if needed)"
echo ""
echo "🔗 Useful commands:"
echo "   netlify status          - Check site status"
echo "   netlify open           - Open site in browser"
echo "   netlify logs           - View deployment logs"
echo "   netlify functions:list - List serverless functions"
echo ""
echo "📚 For more help: netlify help"