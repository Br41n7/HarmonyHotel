# Deployment Guide - Hotel Management System

This guide covers deploying the Hotel Management System to Render.com, a modern cloud platform.

## Prerequisites

- GitHub account
- Render account (free tier available)
- Paystack account for payment processing
- Basic knowledge of Git

## Step-by-Step Deployment

### 1. Prepare Your Code

Ensure all files are committed to your Git repository:

```bash
git init
git add .
git commit -m "Initial commit - Hotel Management System"
```

### 2. Create GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Name it: `hotel-management-system`
3. Push your code:

```bash
git remote add origin https://github.com/yourusername/hotel-management-system.git
git branch -M main
git push -u origin main
```

### 3. Sign Up for Render

1. Go to [Render.com](https://render.com)
2. Sign up using your GitHub account
3. Authorize Render to access your repositories

### 4. Create PostgreSQL Database

1. From Render Dashboard, click **"New +"** → **"PostgreSQL"**
2. Configure:
   - **Name**: `hotel-db`
   - **Database**: `hotel_management`
   - **User**: `hotel_user`
   - **Region**: Choose closest to your users
   - **Plan**: Free (or paid for production)
3. Click **"Create Database"**
4. **Save the Internal Database URL** - you'll need this later

### 5. Create Redis Instance

1. Click **"New +"** → **"Redis"**
2. Configure:
   - **Name**: `hotel-redis`
   - **Region**: Same as database
   - **Plan**: Free
   - **Maxmemory Policy**: `allkeys-lru`
3. Click **"Create Redis"**
4. **Save the Internal Redis URL**

### 6. Create Web Service

1. Click **"New +"** → **"Web Service"**
2. Connect your GitHub repository
3. Configure:
   - **Name**: `hotel-management-system`
   - **Region**: Same as database
   - **Branch**: `main`
   - **Root Directory**: Leave empty (or `hotel_management` if nested)
   - **Environment**: `Python 3`
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn config.wsgi:application`
   - **Plan**: Free (or paid for production)

### 7. Configure Environment Variables

Add these environment variables in Render:

#### Required Variables

```env
# Django Settings
SECRET_KEY=<generate-a-strong-random-key>
DEBUG=False
ALLOWED_HOSTS=your-app-name.onrender.com

# Database
DATABASE_URL=<paste-internal-database-url-from-step-4>

# Redis
REDIS_URL=<paste-internal-redis-url-from-step-5>

# Paystack
PAYSTACK_SECRET_KEY=<your-paystack-secret-key>
PAYSTACK_PUBLIC_KEY=<your-paystack-public-key>
PAYSTACK_CALLBACK_URL=https://your-app-name.onrender.com/payments/verify/

# Python Version
PYTHON_VERSION=3.11.0
```

#### Optional Variables (for email)

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@hotel.com
```

### 8. Generate SECRET_KEY

Generate a secure secret key:

```python
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Or use an online generator: https://djecrety.ir/

### 9. Get Paystack API Keys

1. Sign up at [Paystack](https://paystack.com)
2. Go to Settings → API Keys & Webhooks
3. Copy your **Secret Key** and **Public Key**
4. Add them to Render environment variables

### 10. Configure Paystack Webhook

1. In Paystack Dashboard, go to Settings → API Keys & Webhooks
2. Add webhook URL:
   ```
   https://your-app-name.onrender.com/payments/webhook/
   ```
3. Save the webhook

### 11. Deploy

1. Click **"Create Web Service"**
2. Render will automatically:
   - Clone your repository
   - Install dependencies
   - Run migrations
   - Create superuser
   - Collect static files
   - Start the application

3. Monitor the deployment logs for any errors

### 12. Verify Deployment

1. Visit your app: `https://your-app-name.onrender.com`
2. Test the following:
   - Homepage loads correctly
   - User registration works
   - Login works
   - Room listing displays
   - Static files load (CSS, JS, images)

### 13. Access Admin Panel

1. Go to: `https://your-app-name.onrender.com/admin`
2. Login with default credentials:
   - **Email**: `admin@hotel.com`
   - **Password**: `admin123`
3. **IMPORTANT**: Change the admin password immediately!

### 14. Create Room Data

1. Login to admin panel
2. Create Room Categories:
   - Add categories (Standard, Deluxe, Suite, etc.)
   - Set prices and amenities
   - Upload category images

3. Create Rooms:
   - Add individual rooms
   - Assign to categories
   - Set floor numbers
   - Upload room images

## Post-Deployment Configuration

### Update ALLOWED_HOSTS

If you have a custom domain, update `ALLOWED_HOSTS`:

```env
ALLOWED_HOSTS=your-app-name.onrender.com,yourdomain.com,www.yourdomain.com
```

### Configure Custom Domain (Optional)

1. In Render Dashboard, go to your web service
2. Click **"Settings"** → **"Custom Domain"**
3. Add your domain
4. Update DNS records as instructed
5. Render will automatically provision SSL certificate

### Enable Auto-Deploy

Render automatically deploys when you push to GitHub:

1. Make changes locally
2. Commit and push:
   ```bash
   git add .
   git commit -m "Update feature"
   git push origin main
   ```
3. Render will automatically deploy

## Monitoring and Maintenance

### View Logs

1. Go to your web service in Render Dashboard
2. Click **"Logs"** tab
3. Monitor for errors or issues

### Database Backups

Render automatically backs up PostgreSQL databases on paid plans.

For manual backup:
```bash
# Connect to your database
pg_dump $DATABASE_URL > backup.sql
```

### Performance Monitoring

Monitor your application:
- Response times
- Error rates
- Database queries
- Memory usage

### Scaling

To handle more traffic:

1. **Vertical Scaling**: Upgrade to a larger instance
2. **Horizontal Scaling**: Add more instances (paid plans)
3. **Database Scaling**: Upgrade database plan

## Troubleshooting

### Common Issues

#### 1. Static Files Not Loading

**Solution:**
```bash
# Ensure build.sh runs collectstatic
python manage.py collectstatic --no-input
```

Check `STATIC_ROOT` and `STATIC_URL` in settings.

#### 2. Database Connection Errors

**Solution:**
- Verify `DATABASE_URL` is correct
- Check database is running in Render Dashboard
- Ensure database and web service are in same region

#### 3. Payment Not Working

**Solution:**
- Verify Paystack keys are correct
- Check webhook URL is configured
- Test with Paystack test keys first
- Check payment logs in admin panel

#### 4. 502 Bad Gateway

**Solution:**
- Check application logs for errors
- Verify `gunicorn` is starting correctly
- Check `Start Command` is correct
- Ensure all dependencies are installed

#### 5. Environment Variables Not Loading

**Solution:**
- Verify all required variables are set
- Check for typos in variable names
- Restart the service after adding variables

### Debug Mode

**Never enable DEBUG=True in production!**

For debugging:
1. Check logs in Render Dashboard
2. Use logging in your code
3. Monitor error tracking services

## Security Checklist

- [ ] `DEBUG=False` in production
- [ ] Strong `SECRET_KEY` generated
- [ ] `ALLOWED_HOSTS` properly configured
- [ ] HTTPS enabled (automatic on Render)
- [ ] Admin password changed from default
- [ ] Database credentials secure
- [ ] Paystack keys kept secret
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Regular security updates

## Performance Optimization

### 1. Enable Caching

Redis is already configured. Monitor cache hit rates.

### 2. Database Optimization

- Add indexes to frequently queried fields
- Use `select_related` and `prefetch_related`
- Monitor slow queries

### 3. Static Files

- Files are compressed with WhiteNoise
- Consider CDN for large media files

### 4. Monitoring

Set up monitoring:
- Sentry for error tracking
- New Relic for performance
- Uptime monitoring

## Backup Strategy

### Database Backups

1. **Automatic**: Render provides automatic backups (paid plans)
2. **Manual**: Use `pg_dump` for manual backups
3. **Schedule**: Set up regular backup schedule

### Code Backups

- Code is backed up in GitHub
- Tag releases for easy rollback
- Keep deployment documentation updated

## Rollback Procedure

If deployment fails:

1. Go to Render Dashboard
2. Click **"Manual Deploy"**
3. Select previous successful commit
4. Deploy

Or via Git:
```bash
git revert HEAD
git push origin main
```

## Support Resources

- **Render Documentation**: https://render.com/docs
- **Django Documentation**: https://docs.djangoproject.com
- **Paystack Documentation**: https://paystack.com/docs
- **Project Issues**: GitHub Issues

## Maintenance Schedule

### Daily
- Monitor error logs
- Check payment transactions
- Review booking activity

### Weekly
- Review performance metrics
- Check database size
- Update dependencies if needed

### Monthly
- Security updates
- Database optimization
- Backup verification
- Performance review

## Cost Estimation

### Free Tier (Render)
- Web Service: Free (with limitations)
- PostgreSQL: Free (limited storage)
- Redis: Free (limited memory)

**Limitations:**
- Services spin down after inactivity
- Limited resources
- No auto-scaling

### Paid Plans
- **Starter**: $7/month per service
- **Standard**: $25/month per service
- **Pro**: $85/month per service

**Benefits:**
- Always-on services
- More resources
- Auto-scaling
- Better support

## Next Steps

After successful deployment:

1. **Test thoroughly**
   - All user flows
   - Payment processing
   - Email notifications
   - API endpoints

2. **Set up monitoring**
   - Error tracking
   - Performance monitoring
   - Uptime monitoring

3. **Configure backups**
   - Database backups
   - Media file backups

4. **Documentation**
   - Update README with live URLs
   - Document any custom configurations

5. **Marketing**
   - Share your application
   - Gather user feedback
   - Iterate and improve

## Conclusion

Your Hotel Management System is now deployed and ready for production use!

For questions or issues:
- Check the logs first
- Review this guide
- Consult Render documentation
- Open an issue on GitHub

Happy hosting! 🚀