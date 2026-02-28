#!/usr/bin/env python3
"""
MCP服务入口文件 - 支持stdio协议
基于mcp包的标准stdio实现
"""
from mcp.server.fastmcp import FastMCP
from miku_ai import get_wexin_article
import asyncio
from typing import List

# 创建FastMCP实例
mcp = FastMCP("微信文章搜索服务")

@mcp.tool()
async def search_wechat_articles(query: str, top_num: int = 5) -> str:
    """
    搜索微信公众号文章

    Args:
        query: 搜索关键词
        top_num: 返回文章数量，默认为5

    Returns:
        JSON格式的搜索结果
    """
    if not query.strip():
        return '{"error": "查询参数不能为空"}'
    
    articles = await get_wexin_article(query.strip(), top_num)
    
    result = {
        "articles": articles,
        "total_count": len(articles)
    }
    
    import json
    return json.dumps(result, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    mcp.run()