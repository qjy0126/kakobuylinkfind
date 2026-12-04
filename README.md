# Kakobuy QC Link · kakobuyqclink.com

独立目录站，域名 [kakobuyqclink.com](https://kakobuyqclink.com)。

信息架构参考 [kakobuyqcsheets.com](https://kakobuyqcsheets.com/)（分类、QC、FAQ、链接转换），视觉与文案独立：青绿强调色、全宽 Hero、品牌名 **Kakobuy QC Link**。

产品图与 `catalog.js` 暂与同目录 `kakobuyqcsheets` 共享（符号链接）。上线前如需独立仓库可再复制并跑 `scripts/build_seo_pages.py`。

## 本地预览

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuyqclink"
python3 -m http.server 5175
```

打开 http://localhost:5175

## 上线

`CNAME` 已写成 `kakobuyqclink.com`。可用 Cloudflare Wrangler（见 `wrangler.toml`）或 GitHub Pages。
