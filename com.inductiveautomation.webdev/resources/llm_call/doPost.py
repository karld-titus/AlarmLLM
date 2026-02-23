def doPost(request, session):

    logger = system.util.getLogger("AlarmLLM")
    try:
        data = request.get('data', {})
        alarms = data.get('alarms', [])[:50]
        user_query = data.get('user_query', '')
        
        formatted_alarms = "\n".join(
            ["%d. %s" % (i+1, str(alarm)) for i, alarm in enumerate(alarms)]
        )

        prompt = """
					You are an industrial automation expert.
					Here is a list of recent alarms:
					%s
					Operator question:
					%s
					[Key notes]
					-eventtype=O (alarm triggered) ,eventtype=1 (The alarm condition returned to normal) ,eventtype=2 (user acknowledge the alarm)
					-the same eventsid refers to same event but  cannot be same event type.
					- do not mention `event_value = usr:Unknown`   just explain what happen
					
					Provide:
					- Direct answer
					-do not use technical terms or table names.
					- Use bullet points
					- Preventive recommendations
					Be concise and structured.
					""" % (formatted_alarms, user_query)

        api_key = "VENICE-INFERENCE-KEY-HJGCo_BiH6-R73n10vmR2UNDcQm87WipNy3OQ9I3IX"
        url = "https://api.venice.ai/api/v1/chat/completions"
        payload = {
            "model": "openai-gpt-oss-120b",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        response = system.net.httpPost(
            url=url,
            contentType="application/json",
            postData=system.util.jsonEncode(payload),
            headerValues={
                "Authorization": "Bearer %s" % api_key
            }
        )
        response_json = system.util.jsonDecode(response)
        
        if "choices" not in response_json:
            logger.error("Unexpected Venice response structure")
            logger.error("Full response: %s" % response)
            return {"analysis": "Unexpected response from Venice API."}

        text = response_json["choices"][0]["message"]["content"]

        logger.info("LLM response length: %d characters" % len(text))
        logger.info("=== WebDev LLM Call Completed Successfully ===")

        return {
        "json": {
            "analysis": text	
            }
        }

    except Exception as e:
        logger.error("Venice LLM error: %s" % str(e))
        logger.error("=== WebDev LLM Call Failed ===")
        return {
        "json":{
        	"analysis": "Error occurred while analyzing alarms. Check Gateway logs."}
        	}