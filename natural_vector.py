def calculate_kmer_natural_vector(sequence, k):
    """
    calculate the k-mer natural vector of sequence
    :param sequence: DNA or RNA
    :param k: k-mer,1~4
    :return: the k-mer natural vector
    """
    kmer_index = {
        "1": {"A": 0, "C": 1, "G": 2, "T": 3},
        "2": {"AA": 0, "CA": 1, "GA": 2, "TA": 3,
              "AC": 4, "CC": 5, "GC": 6, "TC": 7,
              "AG": 8, "CG": 9, "GG": 10, "TG": 11,
              "AT": 8, "CT": 9, "GT": 10, "TT": 12},
        "3": {"AAA": 0, "CAA": 1, "GAA": 2, "TAA": 3,
              "ACA": 4, "CCA": 5, "GCA": 6, "TCA": 7,
              "AGA": 8, "CGA": 9, "GGA": 10, "TGA": 11,
              "ATA": 12, "CTA": 13, "GTA": 14, "TTA": 15,
              "AAC": 16, "CAC": 17, "GAC": 18, "TAC": 19,
              "ACC": 20, "CCC": 21, "GCC": 22, "TCC": 23,
              "AGC": 24, "CGC": 25, "GGC": 26, "TGC": 27,
              "ATC": 28, "CTC": 29, "GTC": 30, "TTC": 31,
              "AAG": 32, "CAG": 33, "GAG": 34, "TAG": 35,
              "ACG": 36, "CCG": 37, "GCG": 38, "TCG": 39,
              "AGG": 40, "CGG": 41, "GGG": 42, "TGG": 43,
              "ATG": 44, "CTG": 45, "GTG": 46, "TTG": 47,
              "AAT": 48, "CAT": 49, "GAT": 50, "TAT": 51,
              "ACT": 52, "CCT": 53, "GCT": 54, "TCT": 55,
              "AGT": 56, "CGT": 57, "GGT": 58, "TGT": 59,
              "ATT": 60, "CTT": 61, "GTT": 62, "TTT": 63},
        "4": {"AAAA": 0, "CAAA": 1, "GAAA": 2, "TAAA": 3,
              "ACAA": 4, "CCAA": 5, "GCAA": 6, "TCAA": 7,
              "AGAA": 8, "CGAA": 9, "GGAA": 10, "TGAA": 11,
              "ATAA": 12, "CTAA": 13, "GTAA": 14, "TTAA": 15,
              "AACA": 16, "CACA": 17, "GACA": 18, "TACA": 19,
              "ACCA": 20, "CCCA": 21, "GCCA": 22, "TCCA": 23,
              "AGCA": 24, "CGCA": 25, "GGCA": 26, "TGCA": 27,
              "ATCA": 28, "CTCA": 29, "GTCA": 30, "TTCA": 31,
              "AAGA": 32, "CAGA": 33, "GAGA": 34, "TAGA": 35,
              "ACGA": 36, "CCGA": 37, "GCGA": 38, "TCGA": 39,
              "AGGA": 40, "CGGA": 41, "GGGA": 42, "TGGA": 43,
              "ATGA": 44, "CTGA": 45, "GTGA": 46, "TTGA": 47,
              "AATA": 48, "CATA": 49, "GATA": 50, "TATA": 51,
              "ACTA": 52, "CCTA": 53, "GCTA": 54, "TCTA": 55,
              "AGTA": 56, "CGTA": 57, "GGTA": 58, "TGTA": 59,
              "ATTA": 60, "CTTA": 61, "GTTA": 62, "TTTA": 63,
              "AAAC": 64, "CAAC": 65, "GAAC": 66, "TAAC": 67,
              "ACAC": 68, "CCAC": 69, "GCAC": 70, "TCAC": 71,
              "AGAC": 72, "CGAC": 73, "GGAC": 74, "TGAC": 75,
              "ATAC": 76, "CTAC": 77, "GTAC": 78, "TTAC": 79,
              "AACC": 80, "CACC": 81, "GACC": 82, "TACC": 83,
              "ACCC": 84, "CCCC": 85, "GCCC": 86, "TCCC": 87,
              "AGCC": 88, "CGCC": 89, "GGCC": 90, "TGCC": 91,
              "ATCC": 92, "CTCC": 93, "GTCC": 94, "TTCC": 95,
              "AAGC": 96, "CAGC": 97, "GAGC": 98, "TAGC": 99,
              "ACGC": 100, "CCGC": 101, "GCGC": 102, "TCGC": 103,
              "AGGC": 104, "CGGC": 105, "GGGC": 106, "TGGC": 107,
              "ATGC": 108, "CTGC": 109, "GTGC": 110, "TTGC": 111,
              "AATC": 112, "CATC": 113, "GATC": 114, "TATC": 115,
              "ACTC": 116, "CCTC": 117, "GCTC": 118, "TCTC": 119,
              "AGTC": 120, "CGTC": 121, "GGTC": 122, "TGTC": 123,
              "ATTC": 124, "CTTC": 125, "GTTC": 126, "TTTC": 127,
              "AAAG": 128, "CAAG": 129, "GAAG": 130, "TAAG": 131,
              "ACAG": 132, "CCAG": 133, "GCAG": 134, "TCAG": 135,
              "AGAG": 136, "CGAG": 137, "GGAG": 138, "TGAG": 139,
              "ATAG": 140, "CTAG": 141, "GTAG": 142, "TTAG": 143,
              "AACG": 144, "CACG": 145, "GACG": 146, "TACG": 147,
              "ACCG": 148, "CCCG": 149, "GCCG": 150, "TCCG": 151,
              "AGCG": 152, "CGCG": 153, "GGCG": 154, "TGCG": 155,
              "ATCG": 156, "CTCG": 157, "GTCG": 158, "TTCG": 159,
              "AAGG": 160, "CAGG": 161, "GAGG": 162, "TAGG": 163,
              "ACGG": 164, "CCGG": 165, "GCGG": 166, "TCGG": 167,
              "AGGG": 168, "CGGG": 169, "GGGG": 170, "TGGG": 171,
              "ATGG": 172, "CTGG": 173, "GTGG": 174, "TTGG": 175,
              "AATG": 176, "CATG": 177, "GATG": 178, "TATG": 179,
              "ACTG": 180, "CCTG": 181, "GCTG": 182, "TCTG": 183,
              "AGTG": 184, "CGTG": 185, "GGTG": 186, "TGTG": 187,
              "ATTG": 188, "CTTG": 189, "GTTG": 190, "TTTG": 191,
              "AAAT": 192, "CAAT": 193, "GAAT": 194, "TAAT": 195,
              "ACAT": 196, "CCAT": 197, "GCAT": 198, "TCAT": 199,
              "AGAT": 200, "CGAT": 201, "GGAT": 202, "TGAT": 203,
              "ATAT": 204, "CTAT": 205, "GTAT": 206, "TTAT": 207,
              "AACT": 208, "CACT": 209, "GACT": 210, "TACT": 211,
              "ACCT": 212, "CCCT": 213, "GCCT": 214, "TCCT": 215,
              "AGCT": 216, "CGCT": 217, "GGCT": 218, "TGCT": 219,
              "ATCT": 220, "CTCT": 221, "GTCT": 222, "TTCT": 223,
              "AAGT": 224, "CAGT": 225, "GAGT": 226, "TAGT": 227,
              "ACGT": 228, "CCGT": 229, "GCGT": 230, "TCGT": 231,
              "AGGT": 232, "CGGT": 233, "GGGT": 234, "TGGT": 235,
              "ATGT": 236, "CTGT": 237, "GTGT": 238, "TTGT": 239,
              "AATT": 240, "CATT": 241, "GATT": 242, "TATT": 243,
              "ACTT": 244, "CCTT": 245, "GCTT": 246, "TCTT": 247,
              "AGTT": 248, "CGTT": 249, "GGTT": 250, "TGTT": 251,
              "ATTT": 252, "CTTT": 253, "GTTT": 254, "TTTT": 255}
    }

    n = len(sequence)
    kmer_positions = {kmer: [i + 1 for i in range(n - k + 1) if sequence[i:i + k] == kmer]
                      for kmer in kmer_index[str(k)].keys()}

    # Part A: frequencies
    kmer_freq = [len(positions) for kmer, positions in kmer_positions.items()]
    # print(["{}:{}".format(kmer,len(v)) for kmer,v in kmer_positions.items()])

    # Part B: average positions
    kmer_avg_pos = [round(sum(positions) / len(positions), 3)
                    if len(positions) != 0 else 0
                    for kmer, positions in kmer_positions.items()]
    # print(["{}:{}".format(kmer,sum(v)/len(v) if len(v) != 0 else 0)
    #        for kmer,v in kmer_positions.items()])

    # Part C: 2-th central moment of position
    kmer_central_moments = []
    kmer_central_moments_dict = {}
    for kmer, positions in kmer_positions.items():
        count_kmer = len(positions)
        if count_kmer != 0:
            mu_pos = sum(positions) / count_kmer
            kmer_central_moments.append(round(
                sum([pow(pos - mu_pos, 2) for pos in positions]) /
                (count_kmer * (n - k + 1)), 3))
            kmer_central_moments_dict[kmer] = round(
                sum([pow(pos - mu_pos, 2) for pos in positions]) /
                (count_kmer * (n - k + 1)), 3)
        else:
            kmer_central_moments.append(0)
            kmer_central_moments_dict[kmer] = 0
    # print("{}:{}".format(kmer, v)
    #       for kmer, v in kmer_central_moments_dict.items())
    return kmer_freq + kmer_avg_pos + kmer_central_moments


