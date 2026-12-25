// Why this file exists: it turns the report page into a PDF, so both always hold the same words.
// It opens index.html in a real browser and "prints" it. The page's own print rules pick what is shown.
//   Run: node make_pdf.js
const { chromium } = require('playwright')
const path = require('path')
;(async () => {
  const browser = await chromium.launch()
  const page = await browser.newPage({ colorScheme: 'light' })
  await page.goto('file://' + path.join(__dirname, 'index.html'), { waitUntil: 'networkidle' })
  await page.pdf({
    path: path.join(__dirname, 'Rebuilding knowledge atlas.pdf'), preferCSSPageSize: true, printBackground: true, tagged: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font:8px sans-serif;width:100%;padding:0 13mm;display:flex;justify-content:space-between;color:#444"><span>Rebuilding knowledge atlas, December 25, 2026</span><span class="pageNumber"></span></div>',
  })
  await browser.close()
})()
