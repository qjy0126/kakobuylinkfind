# Kakobuy Spreadsheet · kakobuylinkfind.com

独立目录站，域名 [kakobuylinkfind.com](https://kakobuylinkfind.com)。

品牌 **Kakobuy Spreadsheet**：分类浏览、QC 预览、FAQ、链接转换；首页视觉参考 kakobuywithqc，功能基于 kakobuyqclink 静态站。

商品图走 CDN：`https://cdn.jsdelivr.net/gh/qjy0126/kakobuyqcsheets@main/`。邀请码 `9v88f`，优惠码 `KAKOCARE`。

## 本地预览

```bash
cd "/Users/cusky/Desktop/kakobuy网站/kakobuylinkfind"
python3 -m http.server 5175
```

打开 http://localhost:5175

## 上线

`CNAME` / `wrangler.toml` 已指向 `kakobuylinkfind.com`。Cloudflare Wrangler 或 GitHub Pages 部署前请确认 DNS。
