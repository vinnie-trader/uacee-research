// Run with Playwright installed and its Chromium browser available.
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function main() {
  const browser = await chromium.launch({ channel: process.env.CHROME_CHANNEL || undefined });
  try {
    const page = await browser.newPage();
    const errors = [], network = [];
    page.on('pageerror', e => errors.push(e.message));
    page.on('request', r => { if (/^https?:/.test(r.url())) network.push(r.url()); });
    await page.goto(pathToFileURL(path.join(__dirname, '../library/genesis-35.html')).href);
    const rows = page.locator('tbody tr');
    assert.equal(await rows.count(), 35);
    await page.getByLabel('Topic', {exact:true}).selectOption('Software testing');
    assert.equal(await rows.count(), 13);
    await page.getByLabel('Register year', {exact:true}).selectOption('2024');
    await page.getByLabel('Review evidence').selectOption('cited');
    assert.deepEqual(await rows.locator('td:first-child').allTextContents(), ['RP-007']);
    await page.getByRole('button', {name:'Clear filters'}).click();
    await page.getByLabel('Review evidence').selectOption('cited');
    assert.equal(await rows.count(), 20);
    await page.getByLabel('Review evidence').selectOption('uncited');
    assert.equal(await rows.count(), 15);
    await page.getByLabel('Contribution role').selectOption('core');
    assert.equal(await rows.count(), 0);
    assert.equal(await page.locator('#empty').isVisible(), true);
    await page.getByRole('button', {name:'Clear filters'}).click();
    await page.getByLabel('Show first').selectOption('3');
    assert.equal(await page.locator('#count').innerText(), 'Showing 3 of 35 matches');
    assert.deepEqual(await rows.locator('td:first-child').allTextContents(), ['RP-001','RP-002','RP-003']);
    for (const query of ['EVALPLUS','rp-006','2305.01210','amplification']) {
      await page.getByLabel('Find a paper').fill(query);
      assert.equal(await rows.locator('td:first-child').innerText(), 'RP-006');
    }
    await rows.locator('summary').click();
    assert.equal(await page.getByRole('link', {name:'Open publication record'}).getAttribute('href'),
                 'https://arxiv.org/abs/2305.01210');
    assert.equal(await rows.getByText('Q5 · QA coverage', {exact:false}).isVisible(), true);
    await page.setViewportSize({width:375,height:812});
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.getByLabel('Find a paper').fill('rp-016');
    await rows.locator('summary').click();
    await rows.getByRole('link', {name:'Open the RP-016 finding for review'}).click();
    assert.equal(await page.getByRole('heading', {name:'What the paper supports'}).isVisible(), true);
    assert.equal(await page.getByText('Candidate · pending human review', {exact:true}).isVisible(), true);
    assert.equal(await page.getByRole('link', {name:'Read PDF page 9'}).getAttribute('href'),
                 'https://coinse.github.io/publications/pdfs/Barr2015qd.pdf#page=9');
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.getByRole('link', {name:'Paper register', exact:true}).click();
    assert.equal(await rows.count(), 35);
    assert.deepEqual(errors, []);
    assert.deepEqual(network, []);
    console.log('PASS · browser search, combined filters, review evidence, Top N, source and RP-016 review drill-down, mobile width, zero network requests');
  } finally {
    await browser.close();
  }
}
main().catch(e => { console.error(e); process.exitCode = 1; });
