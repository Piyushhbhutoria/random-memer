#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Author  : Piyushh Bhutoria (piyushbhutoria98@gmail.com)
Flask API to return random meme images
"""

import random
import time
import cloudscraper
from bs4 import BeautifulSoup
from flask import Flask, send_file
from PIL import Image
from io import BytesIO

app = Flask(__name__)

# Create a shared cloudscraper instance to reuse sessions
_scraper = cloudscraper.create_scraper(
    browser={
        'browser': 'chrome',
        'platform': 'darwin',
        'desktop': True
    }
)

def get_new_memes():
    """Scrapes the website and extracts webp image URLs from top 10 articles

    Returns:
        imgs [list]: List of webp image URLs
    """
    url = 'https://www.memedroid.com/memes/tag/programming'
    
    try:
        response = _scraper.get(url, timeout=30)
        response.raise_for_status()
    except Exception:
        # If cloudscraper fails, try with delay
        time.sleep(2)
        response = _scraper.get(url, timeout=30)
        response.raise_for_status()
    
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Find the div with class 'gallery-memes-container'
    gallery_div = soup.find('div', class_='gallery-memes-container')
    if not gallery_div:
        return []
    
    # Extract top 10 article tags
    articles = gallery_div.find_all('article', limit=10)
    imgs = []
    for article in articles:
        # Find img tags within each article
        img_buttons = article.find_all('button')
        # extract data-picture from each button
        for img_button in img_buttons:
            data_picture = img_button.get('data-picture')
            if data_picture:
                imgs.append(data_picture)
    return imgs


def serve_pil_image(pil_img, format='WEBP'):
    """Stores the downloaded image file in-memory
    and sends it as response

    Args:
        pil_img: Pillow Image object
        format: Image format (default: WEBP)

    Returns:
        [response]: Sends image file as response
    """
    img_io = BytesIO()
    if format.upper() == 'WEBP':
        pil_img.save(img_io, 'WEBP', quality=85)
        mimetype = 'image/webp'
    else:
        pil_img.save(img_io, format, quality=70)
        mimetype = f'image/{format.lower()}'
    img_io.seek(0)
    return send_file(img_io, mimetype=mimetype)

@app.after_request
def set_response_headers(response):
    """Sets Cache-Control header to no-cache so GitHub
    fetches new image everytime
    """
    response.headers['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route("/", methods=['GET'])
def return_meme():
    try:
        memes = get_new_memes()
        if not memes:
            return {'error': 'No webp images found in top 10 articles. The website structure may have changed.'}, 500
        
        img_url = random.choice(memes)
        res = _scraper.get(img_url, stream=True, timeout=30)
        res.raise_for_status()
        res.raw.decode_content = True
        img = Image.open(res.raw)
        return serve_pil_image(img, format='WEBP')
    except Exception as e:
        return {'error': f'Failed to fetch meme: {str(e)}'}, 500
