'''A system receives a stream of messages along with timestamps.

If the same message was successfully delivered within the last k seconds, then the new message is considered a duplicate and should be dropped.

Otherwise, the message should be delivered.

Return an array containing:

"true" → if the message is delivered
"false" → if the message is dropped as duplicate

'''

def getMessageStatus(timeStamps, messages, k):
    if (timeStamps is None or messages is None) or (len(timeStamps) != len(messages)) or (len(timeStamps) == 0 or len(messages) == 0):
        return []
    result_arr = []
    arrivalTimestamp = dict()

    for i in range(len(messages)):
        currentMessage = messages[i]
        currentTimestamp = timeStamps[i]

        if currentMessage in arrivalTimestamp:
            previousTimestamp = arrivalTimestamp[currentMessage]
            elapsedTime = currentTimestamp - previousTimestamp
            
            if elapsedTime <= k:
                result_arr.append("false")
            else:
                result_arr.append("true")
                arrivalTimestamp[currentMessage] = currentTimestamp
            continue
        result_arr.append("true")
        arrivalTimestamp[currentMessage] = currentTimestamp
    return result_arr


timestamps = [1, 4, 5, 9, 10, 14]

messages = [
    "hello",
    "bye",
    "bye",
    "bye",
    "bye",
    "hello"
]

k = 5
# timestamps = [1, 6]
# messages = ["hello", "hello"]
# k = 5
print(getMessageStatus(timestamps,messages,k))