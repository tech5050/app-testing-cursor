# 🚀 Deploy to Netlify - Complete Guide

## Method 1: CLI Deployment (Recommended)

### Prerequisites
1. **Netlify Account**: Sign up at [netlify.com](https://netlify.com)
2. **Netlify CLI**: Install globally with `npm install -g netlify-cli`

### Step-by-Step CLI Deployment

#### 1. Login to Netlify
```bash
netlify login
```
This will open your browser for authentication. Complete the login process.

#### 2. Deploy Your Site
```bash
# Deploy to preview (draft)
netlify deploy

# Deploy to production
netlify deploy --prod

# Deploy with custom message
netlify deploy --prod --message "Portfolio website update"
```

#### 3. Follow the Prompts
- Choose "Create & configure a new site"
- Select your team
- Choose a site name (or let Netlify generate one)
- Confirm the publish directory (should be `.` for current directory)

## Method 2: Manual Deployment via Netlify Dashboard

### Step 1: Prepare Your Files
1. Ensure all files are in your project directory:
   - `index.html`
   - `styles.css`
   - `script.js`
   - `netlify.toml` (optional but recommended)

### Step 2: Upload to Netlify
1. Go to [app.netlify.com](https://app.netlify.com)
2. Click "New site from Git" or "Deploy manually"
3. Drag and drop your project folder
4. Wait for deployment to complete

### Step 3: Configure Your Site
1. **Custom Domain**: Add your domain in Site settings
2. **HTTPS**: Enable SSL certificate
3. **Form Handling**: Configure form submissions if needed

## Method 3: GitHub Integration (Recommended for Updates)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Initial portfolio website"
git branch -M main
git remote add origin https://github.com/yourusername/portfolio-website.git
git push -u origin main
```

### Step 2: Connect to Netlify
1. In Netlify dashboard, click "New site from Git"
2. Choose GitHub and select your repository
3. Configure build settings:
   - Build command: (leave empty for static sites)
   - Publish directory: `.`
4. Deploy!

## 🔧 Configuration Options

### netlify.toml Settings
The included `netlify.toml` file provides:
- **Build Configuration**: Specifies publish directory
- **Redirects**: Handles SPA routing
- **Headers**: Security headers for your site
- **Environment**: Node.js version specification

### Custom Build Commands
If you need to build your project:
```toml
[build]
  publish = "dist"
  command = "npm run build"
```

## 📱 Post-Deployment

### 1. Test Your Site
- Check all pages load correctly
- Test responsive design on mobile
- Verify forms work properly
- Test all interactive elements

### 2. Performance Optimization
- Enable Netlify's asset optimization
- Configure CDN settings
- Enable image optimization

### 3. Analytics & Monitoring
- Add Google Analytics
- Enable Netlify Analytics
- Set up error monitoring

## 🚨 Troubleshooting

### Common Issues

#### Build Failures
```bash
# Check build logs
netlify logs

# Test build locally
netlify build
```

#### Authentication Issues
```bash
# Clear authentication
netlify logout

# Re-authenticate
netlify login
```

#### File Not Found Errors
- Ensure `index.html` is in the root directory
- Check file permissions
- Verify all assets are included

### Debug Commands
```bash
# Enable debug mode
netlify deploy --debug

# Check site status
netlify status

# View deployment history
netlify list
```

## 🔄 Continuous Deployment

### Automatic Updates
1. Connect your GitHub repository
2. Netlify will auto-deploy on every push
3. Preview deployments for pull requests
4. Branch deployments for testing

### Environment Variables
Set in Netlify dashboard:
- `NODE_ENV=production`
- `API_URL=your-api-endpoint`
- Custom environment variables

## 📊 Monitoring & Analytics

### Netlify Analytics
- Page views and unique visitors
- Performance metrics
- Error tracking
- Form submissions

### Custom Analytics
- Google Analytics 4
- Hotjar for user behavior
- Sentry for error tracking

## 🎯 Next Steps

After successful deployment:

1. **Custom Domain**: Add your own domain
2. **SSL Certificate**: Enable HTTPS
3. **Form Handling**: Configure contact form
4. **SEO**: Add meta tags and sitemap
5. **Performance**: Optimize images and assets
6. **Monitoring**: Set up analytics and alerts

## 📞 Support

- **Netlify Docs**: [docs.netlify.com](https://docs.netlify.com)
- **Community**: [community.netlify.com](https://community.netlify.com)
- **CLI Help**: `netlify help`

---

**Your portfolio website is ready to deploy! Choose the method that works best for you.**