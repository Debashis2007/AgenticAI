"""Standard Tools for Python Agents"""

import json
import asyncio
import httpx
from typing import Any, Callable, Dict, List
from datetime import datetime


class ToolSet:
    """Collection of standard tools"""

    @staticmethod
    async def calculator(operation: str, a: float, b: float) -> float:
        """Perform mathematical calculation"""
        operations = {
            "add": lambda x, y: x + y,
            "subtract": lambda x, y: x - y,
            "multiply": lambda x, y: x * y,
            "divide": lambda x, y: x / y if y != 0 else None,
            "power": lambda x, y: x ** y,
        }

        if operation not in operations:
            raise ValueError(f"Unknown operation: {operation}")

        return operations[operation](a, b)

    @staticmethod
    async def search_memory(query: str, memory: Dict[str, Any]) -> List[str]:
        """Search in memory storage"""
        results = []
        query_lower = query.lower()

        for key, value in memory.items():
            if query_lower in key.lower() or query_lower in str(value).lower():
                results.append(f"{key}: {value}")

        return results

    @staticmethod
    async def get_current_time() -> str:
        """Get current time"""
        return datetime.now().isoformat()

    @staticmethod
    async def fetch_web(url: str) -> str:
        """Fetch content from web (simulated)"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, timeout=5.0)
                return response.text[:500]  # Return first 500 chars
        except Exception as e:
            return f"Error fetching {url}: {str(e)}"

    @staticmethod
    async def parse_json(data: str) -> Dict[str, Any]:
        """Parse JSON data"""
        try:
            return json.loads(data)
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON: {str(e)}"}

    @staticmethod
    async def generate_summary(text: str, max_words: int = 50) -> str:
        """Generate summary of text"""
        words = text.split()
        if len(words) <= max_words:
            return text

        summary = " ".join(words[:max_words])
        return summary + "..."

    @staticmethod
    async def store_data(key: str, value: Any, storage: Dict[str, Any]) -> bool:
        """Store data in memory"""
        storage[key] = value
        return True

    @staticmethod
    async def retrieve_data(key: str, storage: Dict[str, Any]) -> Any:
        """Retrieve data from memory"""
        return storage.get(key, None)


def create_custom_tool(
    name: str,
    description: str,
    func: Callable,
    parameters: Dict[str, str] = None
) -> Dict[str, Any]:
    """Create a custom tool definition"""
    return {
        "name": name,
        "description": description,
        "function": func,
        "parameters": parameters or {},
    }


def create_math_tool() -> Dict[str, Any]:
    """Create math tool"""
    return create_custom_tool(
        name="calculator",
        description="Performs mathematical operations",
        func=ToolSet.calculator,
        parameters={
            "operation": "str (add, subtract, multiply, divide, power)",
            "a": "float",
            "b": "float"
        }
    )


def create_memory_tool() -> Dict[str, Any]:
    """Create memory search tool"""
    return create_custom_tool(
        name="search_memory",
        description="Searches through stored memories",
        func=ToolSet.search_memory,
        parameters={
            "query": "str (search query)",
            "memory": "dict (memory storage)"
        }
    )


def create_time_tool() -> Dict[str, Any]:
    """Create time tool"""
    return create_custom_tool(
        name="get_current_time",
        description="Returns current time",
        func=ToolSet.get_current_time,
        parameters={}
    )


def create_web_tool() -> Dict[str, Any]:
    """Create web fetching tool"""
    return create_custom_tool(
        name="fetch_web",
        description="Fetches content from a URL",
        func=ToolSet.fetch_web,
        parameters={
            "url": "str (URL to fetch)"
        }
    )


def create_json_tool() -> Dict[str, Any]:
    """Create JSON parsing tool"""
    return create_custom_tool(
        name="parse_json",
        description="Parses JSON data",
        func=ToolSet.parse_json,
        parameters={
            "data": "str (JSON string)"
        }
    )


def create_summary_tool() -> Dict[str, Any]:
    """Create summary tool"""
    return create_custom_tool(
        name="generate_summary",
        description="Generates a summary of text",
        func=ToolSet.generate_summary,
        parameters={
            "text": "str (text to summarize)",
            "max_words": "int (max words in summary, default 50)"
        }
    )


def create_storage_tool() -> Dict[str, Any]:
    """Create storage tool"""
    return create_custom_tool(
        name="store_data",
        description="Stores data in memory",
        func=ToolSet.store_data,
        parameters={
            "key": "str (storage key)",
            "value": "any (value to store)",
            "storage": "dict (storage)"
        }
    )


def create_retrieval_tool() -> Dict[str, Any]:
    """Create retrieval tool"""
    return create_custom_tool(
        name="retrieve_data",
        description="Retrieves data from memory",
        func=ToolSet.retrieve_data,
        parameters={
            "key": "str (storage key)",
            "storage": "dict (storage)"
        }
    )


def get_all_tools() -> List[Dict[str, Any]]:
    """Get all standard tools"""
    return [
        create_math_tool(),
        create_memory_tool(),
        create_time_tool(),
        create_web_tool(),
        create_json_tool(),
        create_summary_tool(),
        create_storage_tool(),
        create_retrieval_tool(),
    ]
