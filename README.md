# Random Memer

Flask API to return random programming meme images scrapped from [Memedroid](https://www.memedroid.com/memes/tag/programming).

## Usage Notes

Just add `img` tag in your website / README file and it will display a random meme everytime the website is loaded

```html
<img src='URL' title="Meme" alt="Please refresh the page if the meme doesn't show up.">
```

## How to deploy

### [Railway](https://railway.app/)

1. Sign up/login to [Railway](https://railway.app/)
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Railway will automatically detect it's a Python app and use the `Procfile`
5. Once deployed, Railway will provide a URL (e.g., `your-app.railway.app`)
6. Use this URL in your `<img>` tag

**Note:** Railway provides a free tier with $1 credit per month.
