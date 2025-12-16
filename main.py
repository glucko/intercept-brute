import time
from string import ascii_lowercase

def vigenere_decrypt(ciphertext, key):
    """Decrypt ciphertext using Vigenère cipher."""
    key = key.lower()
    key_indices = [ascii_lowercase.index(k) for k in key]
    plaintext = []
    pos = 0
    for char in ciphertext:
        # ignore non ascii stuff
        if char in ascii_lowercase:
            # actual vigenere part, shifting cipher character according to corresponding key character
            pi = (ascii_lowercase.index(char) - key_indices[pos % len(key)]) % 26
            plaintext.append(ascii_lowercase[pi])
            pos += 1
        else:
            plaintext.append(char)
    return ''.join(plaintext)


def columnar_transposition_decrypt(ciphertext, key):
    """Decrypt ciphertext using Columnar Transposition cipher."""
    n_cols = len(key)
    n_rows = len(ciphertext) // n_cols
    short_cols = len(ciphertext) % n_cols

    key_order = sorted(range(n_cols), key=lambda i: key[i])
    cols = [''] * n_cols
    start = 0

    # rearranges columns
    for i in key_order:
        length = n_rows + (1 if i < short_cols else 0)
        cols[i] = ciphertext[start:start + length]
        start += length

    # assembles plaintext from columns
    plaintext = []
    for i in range(n_rows + 1):
        for col in cols:
            if i < len(col):
                plaintext.append(col[i])
    return ''.join(plaintext)


def try_all_keys(ciphertext, wordlist_path, cribs):
    """Try all single-word keys from dictionary with progress updates."""
    with open(wordlist_path, 'r') as f:
        words = [w.strip() for w in f]

    total = len(words)
    start_time = time.time()

    for i, key in enumerate(words, start=1):
        c_plain = columnar_transposition_decrypt(ciphertext, key)
        v_plain = vigenere_decrypt(c_plain, key)

        # print(v_plain)
        # finishes if all cribs in plaintext
        if all(crib in v_plain for crib in cribs):
            print(f"\nKey found: {key}")
            print(f"Plaintext snippet: {v_plain}")
            return key, v_plain

        # progress every 500 iterations
        if i % 500 == 0 or i == total:
            elapsed = time.time() - start_time
            rate = i / elapsed
            eta = (total - i) / rate if rate > 0 else 0
            print(f"Checked {i}/{total} ({i/total:.2%}) | {rate:.1f} keys/s | ETA: {eta/60:.1f} min", end='\r')

    print("\nNo key found containing all cribs.")
    return None, None


if __name__ == "__main__":
    ciphertext = "GTCPP XQVTK DVANF NGUGY KJGYP GIGKY JGGCJ THVNW OJGUI GPCIQ PVGPC PJWUU VQCDE GAGGO PCJKG NWCQI VQMGG VQGTM ONPCG PGFCT PMQFU NKUJV OJIRT CRQYV FTKIV VUVJN UNGPC UUCPT OPGQK AVOJU MCDNG QUFYU FHGMG GVHTC CVJXV OGIIY LMRPV SPYCI ESIZI SLIXW VRXER PREIS XPXXE VIVVX VLMLE ZXHGX VIMLQ XIGHY QPMXF ERHST XJLMF IVVLS VIWCI XOQKX MXHXM VQXMV TIMCI EVIPP VEWAI RXYSM MIPGM XXMWE YPHII TGVAL IIMIX MEXJX ALIAV GIWJL SMXXY GZVYR LNSZS LRXXV AAELC RYTCR JUAJF BLRCQ RYLBN BRPUN AGNYE GVVFR URTFV VQBUQ BVZYQ NBGNS UJBYE HVGNI UAYUR BQPNG UBFRU BRBSB VFSRR NRGRB NRBZR BNRTA RQRNJ VVSOR URRFN NBNEG SNUNC HNUZF YEEEU RAQFG EIERR PARKQ CCSVW OFWRH OIITG HRUDF WFDCR VKSUV RSZRR OFSOH VCSJS HVUSH OBWZP OPDWH SGVSI PBSGZ VZZWP TOHRK BSRMS SFSPV IAHSO KHBOW ZBKMS HSWFU AFBSO DSOGC SPBCG HHCBH CQKVF OBFWG HBZCA WSQFB MQBGH TKWCQ CCFMS CCFTW ADIGL VVFNJ MUBWW QCIBU IFYHY FINCY OHYVR YQUXA HVBYM QYUBY YNMVN XSYOS LPYLN UHJSW HZSYY ZMIMJ YIUAV YQIZN QIUHY INFYF QQQIA IMLUX NZOIV NJGYM FHVQY CAYBO HQBHN YYFJX CTWIX SHXNM CMANI YNYCI NFILG YMLOH PCIYO".lower()
    ciphertext = ciphertext.replace(" ", "")
    cribs = ["conflict", "half", "finished", "beginning"]
    key, plaintext = try_all_keys(ciphertext, "words_3_8.txt", cribs)
