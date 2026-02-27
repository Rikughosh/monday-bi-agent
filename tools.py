tools = [
    {
        "type": "function",
        "function": {
            "name": "fetch_board",
            "description": "Fetch live data from a monday.com board",
            "parameters": {
                "type": "object",
                "properties": {
                    "board_id": {
                        "type": "integer",
                        "description": "The monday board ID"
                    }
                },
                "required": ["board_id"]
            }
        }
    }
]