import zink as zn

t = "Jan is my boss and we work in New York City."

r = "Jan lives in San Francisco."

x = zn.redact(t, ["person", "city"], use_cache=True, numbered_entities=True)

y = zn.redact(r, ["person", "city"], use_cache=True, numbered_entities=True)


print(x.anonymized_text)
print(y.anonymized_text)