
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Check the current status of an order.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_product_stock",
            "description": "Check product availability and stock quantity.",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {
                        "type": "string"
                    }
                },
                "required": ["product_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_delivery_date",
            "description": "Find the scheduled delivery date of an order.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string"
                    }
                },
                "required": ["order_id"]
            }
        }
    }
]
