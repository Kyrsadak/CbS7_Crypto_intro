# decrypt.py
enc = "4Rj\x12(\\_^(,{\x00c\r,OS]e$j\x18,Dl"
key = "qwertyuioplkjhgfdsazlfmhkb"

def build_prefix_xors(k):
    px = []
    acc = 0
    for ch in k:
        acc ^= ord(ch)
        px.append(acc)
    return px

def decrypt(enc_str, k):
    px = build_prefix_xors(k)
    res = []
    for i, ch in enumerate(enc_str):
        # если ключ короче длины флага, тогда используем prefix по индексу (px[i])
        # иначе нужно убедиться, что ключ достаточной длины — в данном задании ключ длиннее.
        res_ch = chr(ord(ch) ^ px[i])
        res.append(res_ch)
    return "".join(res)

if __name__ == "__main__":
    flag = decrypt(enc, key)
    print("flag:", flag)

