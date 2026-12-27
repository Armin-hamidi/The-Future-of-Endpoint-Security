# Publish to GitHub

1. Extract the ZIP to a folder on your computer. Open the PDF and review the evidence limitations. Decide how to credit authorship and AI assistance accurately, and add your verified name to the manuscript if desired. Do not add an affiliation you do not hold.
2. Choose an appropriate license for your original work before public release. No license was selected on your behalf. Do not relicense third-party material. Check source terms.
3. On https://github.com/new, create an empty repository named `Endpoint-Security-EDR-XDR-Research`. Do not initialize it with a README if using the commands below.
4. Open a terminal in the extracted project folder (the folder containing README.md). Install Git from https://git-scm.com/downloads if it is absent. Run the following commands, replacing YOUR-USERNAME with your GitHub username:

```sh
git init
git add .
git commit -m "Add endpoint security research paper and analysis"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Endpoint-Security-EDR-XDR-Research.git
git push -u origin main
```

Authenticate through GitHub when prompted (a supported credential manager or token, not your account password). If Git requests your identity, configure your own name and email first. Review the online README and open the paper link after pushing. Nothing has been published automatically.
