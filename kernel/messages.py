def system_message(text):
    return {"role": "system", "content": text}


def user_message(text):
    return {"role": "user", "content": text}


def assistant_message(text):
    return {"role": "assistant", "content": text}


def vision_user_message(text, image_b64):
    return {
        "role": "user",
        "content": [
            {"type": "text", "text": text},
            {
                "type": "image_url",
                "image_url": {"url": f"data:image/png;base64,{image_b64}"},
            },
        ],
    }
