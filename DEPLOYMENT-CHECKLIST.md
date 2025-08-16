# 🚀 Quick Deployment Checklist

## ✅ Pre-Deployment Checklist

- [ ] All files are in the project directory
- [ ] `index.html` is the main entry point
- [ ] `netlify.toml` is configured
- [ ] Netlify CLI is installed (`npm install -g netlify-cli`)
- [ ] You have a Netlify account

## 🔐 Authentication

```bash
# Login to Netlify (opens browser)
netlify login
```

## 🚀 Deploy Commands

### Quick Deploy (Production)
```bash
netlify deploy --prod
```

### Preview First, Then Production
```bash
# 1. Deploy to preview
netlify deploy

# 2. Deploy to production
netlify deploy --prod
```

### Using the Script
```bash
./deploy.sh
```

## 📁 Required Files

Your project should contain:
- ✅ `index.html` - Main website
- ✅ `styles.css` - Styling
- ✅ `script.js` - Functionality
- ✅ `netlify.toml` - Configuration
- ✅ `deploy.sh` - Deployment script

## 🌐 After Deployment

1. **Test your site** - Check all pages and functionality
2. **Custom domain** - Add your domain in Netlify dashboard
3. **HTTPS** - SSL certificate is automatic
4. **Form handling** - Configure in Netlify dashboard if needed

## 🔧 Troubleshooting

### If deployment fails:
```bash
# Check status
netlify status

# View logs
netlify logs

# Debug mode
netlify deploy --debug
```

### If not authenticated:
```bash
netlify logout
netlify login
```

## 📱 Test Your Site

After deployment, test:
- [ ] Homepage loads correctly
- [ ] Navigation works
- [ ] Portfolio items display
- [ ] Contact form functions
- [ ] Mobile responsiveness
- [ ] All animations work

---

**🎉 Your portfolio website is ready to deploy!**