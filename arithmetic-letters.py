import json

with open(file="prob_dists.json", mode="r", encoding="utf-8",) as f:
    data = json.load(f)

key: list[str] = [str(c) for c, _ in data["key"].items()]
pdf: list[float] = [float(x) for x in data["pdf"].values()]
cdf: list[float] = [0.0] # [float(x) for x in data["cdf"].values()]
for i in range(1,len(pdf)):
    cdf.append(cdf[i - 1] + pdf[i - 1])

def encode(text: str, length: int = -1, total_probability: float = 1.0) -> float:
    index_float: float = 0.0
    if length == -1:
        length = len(text)

    # context interval width
    ciw: float = total_probability

    for i in range(length):
        c_i = key.index(text[i])
        index_float += cdf[c_i] * ciw
        ciw *= pdf[c_i]
    return index_float # + ciw / 2


def decode(index_float: float, length: int, total_probability: float = 1.0) -> str:
    text: str = ""
    index_temp: float = 0.0

    # context interval width
    ciw: float = total_probability

    for _ in range(length):
        c_i: int = -1
        for i in range(len(key)):
            q = pdf[i]
            c = cdf[i]
            if index_temp + (c * ciw) <= index_float < index_temp + ((c + q) * ciw):
                c_i = i

        index_temp += cdf[c_i] * ciw
        ciw *= pdf[c_i]
        text += key[c_i]
    return text


def main():
    text = "catridingashark"
    length = len(text)
    total_probability = sum(pdf)

    encoded_value = encode(text)
    print(f"Encoded value for '{text}': {encoded_value}")

    decoded_text = decode(encoded_value, length)
    print(f"Decoded text from value {encoded_value}: '{decoded_text}'")


if __name__ == "__main__":
    main()
