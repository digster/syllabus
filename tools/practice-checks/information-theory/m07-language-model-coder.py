# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "transformers", "zstandard"]
# ///
"""MA-01 M07 — GPT-2 as the probability model of a compressor.

Downloads GPT-2 (about 550 MB) and, unless you pass a text file, a novel from Project
Gutenberg. Prints the ideal code length, which an arithmetic coder reaches to within a
few bits, beside gzip, xz and zstd on the same bytes, and the size with the weights
included. A famous book was probably in the training data, so try a text of your own
too: pass its path.
"""
import gzip
import lzma
import math
import sys
import urllib.request

import torch
import transformers
import zstandard

if len(sys.argv) > 1: text = open(sys.argv[1], encoding="utf-8", errors="ignore").read()[:60_000]
else: text = urllib.request.urlopen("https://www.gutenberg.org/files/1342/1342-0.txt").read().decode("utf-8")[40_000:100_000]
tok, lm = transformers.AutoTokenizer.from_pretrained("gpt2"), transformers.AutoModelForCausalLM.from_pretrained("gpt2").eval()
ids, bits = tok(text, return_tensors="pt").input_ids[0], math.log2(50257)
with torch.no_grad():
    for i in range(0, len(ids) - 1, 256):                       # predict 256 tokens at a time from up to 512 before them
        a = max(0, i - 512); x = ids[a:i + 257]
        lp = lm(x[None, :-1]).logits[0].log_softmax(-1)[torch.arange(len(x) - 1), x[1:]]
        bits -= lp[i - a:].sum().item() / math.log(2)
raw = text.encode(); n = len(raw)
size = {"GPT-2 + arithmetic coder": bits / 8, "gzip": len(gzip.compress(raw, 9)), "xz": len(lzma.compress(raw, preset=9)), "zstd": len(zstandard.compress(raw, 19))}
for k, v in size.items(): print(f"{k:25} {v:8.0f} bytes, {8 * v / n:.2f} bits per byte")
weights = sum(p.numel() * p.element_size() for p in lm.parameters()); print(f"with the weights          {weights + size['GPT-2 + arithmetic coder']:,.0f} bytes, {8 * weights / n:,.0f} bits per byte; breaks even after about {weights / (size['xz'] - bits / 8) * n / 1e9:.1f} GB of such text")
ok = size["GPT-2 + arithmetic coder"] < 0.7 * size["xz"]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
