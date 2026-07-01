#!/bin/bash
# DeshiStack Internet Deployment Script
cd "$(dirname "$0")"

echo "------------------------------------------------"
echo "🌐 DeshiStack: Preparing for Internet Launch"
echo "------------------------------------------------"

# 1. Initialize Git if not already done
if [ ! -d ".git" ]; then
    git init
    echo "✅ Initialized Internet Repository."
fi

# 2. Add files
git add webapp.py deshistack_logic.py deshistack_models.py requirements.txt
git commit -m "Initial launch of DeshiStack Bangladesh ERP"

echo ""
echo "------------------------------------------------"
echo "🚀 ALMOST DONE!"
echo "------------------------------------------------"
echo "1. Go to: https://github.com/new"
echo "2. Create a repository named: DeshiStack"
echo "3. Copy the 'URL' of your new repository."
echo "4. Come back here and paste the URL below:"
read -p "Paste GitHub URL here: " GH_URL

git remote add origin $GH_URL
git branch -M main
git push -u origin main

echo ""
echo "✅ SUCCESS! Your code is now on GitHub."
echo "Final Step: Go to https://share.streamlit.io to launch your link!"
