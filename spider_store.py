import time
import random
import uuid
import pymysql
# from bs4 import BeautifulSoup
# from spider_selenium import get_NC_html_content
# from spider.spider_parse import extract_accession
# from spider_parse import extract_version
# from spider_parse import extract_molecule_type
# from spider_parse import extract_source
# from spider_parse import extract_topo
# from spider_parse import extract_length
# from spider_parse import extract_db_link
# from spider_parse import extract_fasta_in_NC


def Insert( VersionID,UuID, VirusID,k, natural_vector):
    data_list = [VersionID,UuID,VirusID]


    data_list.extend(natural_vector)

    conn = pymysql.connect(
        host='localhost',  # MySQL服务器地址
        port=3306,  # MySQL服务器端口号，默认为3306
        user='root',  # MySQL用户名
        password='a1234567',  # MySQL密码
        db='learn'  # 要连接的数据库名
    )

    if k == 1:
        try:
            # 创建游标对象
            with conn.cursor() as cursor:
                # 定义 SQL 语句
                sql = """
                INSERT INTO `VirusNV_1mer` (VersionID,UuID, VirusID,n_A, n_C, n_G, n_T,mu_A, mu_C, mu_G, mu_T,sig_A,sig_C,sig_G,sig_T)
                VALUES ( %s,%s,%s,%s,%s, %s, %s, %s,%s, %s, %s, %s, %s,%s, %s)
                """
                # 执行 SQL 查询
                cursor.execute(sql, data_list)
            # 提交事务
            conn.commit()
        except ValueError:
            print("输入的数据格式错误，请重新输入。")
        except pymysql.Error as e:
            print(f"发生数据库错误: {e}")
            # 发生错误时回滚事务
            conn.rollback()

    elif k == 2:
        try:
            # 创建游标对象
            with conn.cursor() as cursor:
                # 定义 SQL 语句
                sql = """
                INSERT INTO `VirusNV_2mer` (VersionID,UuID, VirusID,n_AA,n_CA,n_GA,n_TA,n_AC,n_CC,n_GC,n_TC,n_AG,n_CG,n_GG,n_TG,n_AT,n_CT,n_GT,n_TT,
                mu_AA,mu_CA,mu_GA,mu_TA,mu_AC,mu_CC,mu_GC,mu_TC,mu_AG,mu_CG,mu_GG,mu_TG,mu_AT,mu_CT,mu_GT,mu_TT,
                sig_AA,sig_CA,sig_GA,sig_TA,sig_AC,sig_CC,sig_GC,sig_TC,sig_AG,sig_CG,sig_GG,sig_TG,sig_AT,sig_CT,sig_GT,sig_TT)
                VALUES (%s,%s,%s,%s,%s,%s,%s, %s, %s, %s, %s,%s,%s,%s, %s, %s, %s, %s,%s,%s,%s, %s, %s, %s, %s,%s,%s,%s, %s, %s, %s, %s,%s,
                %s,%s, %s, %s, %s, %s,%s,%s,%s, %s, %s, %s, %s,%s,%s,%s, %s, %s)
                """
                # 执行 SQL 查询
                cursor.execute(sql, data_list)
            # 提交事务
            conn.commit()


        except ValueError:
            print("输入的数据格式错误，请重新输入。")

        except pymysql.Error as e:
            print(f"发生数据库错误: {e}")
            # 发生错误时回滚事务
            conn.rollback()
    elif k == 3:
        try:
            # 创建游标对象
            with conn.cursor() as cursor:
                # 定义 SQL 语句
                sql = """
                    INSERT INTO `VirusNV_3mer` (VersionID,UuID, VirusID,n_AAA,n_CAA,n_GAA,n_TAA,n_ACA,n_CCA,n_GCA,n_TCA,n_AGA,n_CGA,n_GGA,n_TGA,n_ATA,n_CTA,n_GTA,n_TTA,n_AAC,n_CAC,n_GAC,n_TAC,n_ACC,n_CCC,n_GCC,n_TCC,n_AGC,n_CGC,n_GGC,n_TGC,n_ATC,n_CTC,n_GTC,n_TTC,n_AAG,n_CAG,n_GAG,n_TAG,n_ACG,n_CCG,n_GCG,n_TCG,n_AGG,n_CGG,n_GGG,n_TGG,n_ATG,n_CTG,n_GTG,n_TTG,n_AAT,n_CAT,n_GAT,n_TAT,n_ACT,n_CCT,n_GCT,n_TCT,n_AGT,n_CGT,n_GGT,n_TGT,n_ATT,n_CTT,n_GTT,n_TTT,
                    mu_AAA,mu_CAA,mu_GAA,mu_TAA,mu_ACA,mu_CCA,mu_GCA,mu_TCA,mu_AGA,mu_CGA,mu_GGA,mu_TGA,mu_ATA,mu_CTA,mu_GTA,mu_TTA,mu_AAC,mu_CAC,mu_GAC,mu_TAC,mu_ACC,mu_CCC,mu_GCC,mu_TCC,mu_AGC,mu_CGC,mu_GGC,mu_TGC,mu_ATC,mu_CTC,mu_GTC,mu_TTC,mu_AAG,mu_CAG,mu_GAG,mu_TAG,mu_ACG,mu_CCG,mu_GCG,mu_TCG,mu_AGG,mu_CGG,mu_GGG,mu_TGG,mu_ATG,mu_CTG,mu_GTG,mu_TTG,mu_AAT,mu_CAT,mu_GAT,mu_TAT,mu_ACT,mu_CCT,mu_GCT,mu_TCT,mu_AGT,mu_CGT,mu_GGT,mu_TGT,mu_ATT,mu_CTT,mu_GTT,mu_TTT,
                    sig_AAA,sig_CAA,sig_GAA,sig_TAA,sig_ACA,sig_CCA,sig_GCA,sig_TCA,sig_AGA,sig_CGA,sig_GGA,sig_TGA,sig_ATA,sig_CTA,sig_GTA,sig_TTA,sig_AAC,sig_CAC,sig_GAC,sig_TAC,sig_ACC,sig_CCC,sig_GCC,sig_TCC,sig_AGC,sig_CGC,sig_GGC,sig_TGC,sig_ATC,sig_CTC,sig_GTC,sig_TTC,sig_AAG,sig_CAG,sig_GAG,sig_TAG,sig_ACG,sig_CCG,sig_GCG,sig_TCG,sig_AGG,sig_CGG,sig_GGG,sig_TGG,sig_ATG,sig_CTG,sig_GTG,sig_TTG,sig_AAT,sig_CAT,sig_GAT,sig_TAT,sig_ACT,sig_CCT,sig_GCT,sig_TCT,sig_AGT,sig_CGT,sig_GGT,sig_TGT,sig_ATT,sig_CTT,sig_GTT,sig_TTT)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
                    %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                    """
                # 执行 SQL 查询
                cursor.execute(sql, data_list)
            # 提交事务
            conn.commit()


        except ValueError:
            print("输入的数据格式错误，请重新输入。")

        except pymysql.Error as e:
            print(f"发生数据库错误: {e}")
            # 发生错误时回滚事务
            conn.rollback()

    elif k == 4:
        try:
            # 创建游标对象
            with conn.cursor() as cursor:
                # 定义 SQL 语句
                sql = """
                    INSERT INTO `VirusNV_4mer` (VersionID,UuID, VirusID,n_AAAA,n_CAAA,n_GAAA,n_TAAA,n_ACAA,n_CCAA,n_GCAA,n_TCAA,n_AGAA,n_CGAA,n_GGAA,n_TGAA,n_ATAA,n_CTAA,n_GTAA,n_TTAA,n_AACA,n_CACA,n_GACA,n_TACA,n_ACCA,n_CCCA,n_GCCA,n_TCCA,n_AGCA,n_CGCA,n_GGCA,n_TGCA,n_ATCA,n_CTCA,n_GTCA,n_TTCA,n_AAGA,n_CAGA,n_GAGA,n_TAGA,n_ACGA,n_CCGA,n_GCGA,n_TCGA,n_AGGA,n_CGGA,n_GGGA,n_TGGA,n_ATGA,n_CTGA,n_GTGA,n_TTGA,n_AATA,n_CATA,n_GATA,n_TATA,n_ACTA,n_CCTA,n_GCTA,n_TCTA,n_AGTA,n_CGTA,n_GGTA,n_TGTA,n_ATTA,n_CTTA,n_GTTA,n_TTTA,n_AAAC,n_CAAC,n_GAAC,n_TAAC,n_ACAC,n_CCAC,n_GCAC,n_TCAC,n_AGAC,n_CGAC,n_GGAC,n_TGAC,n_ATAC,n_CTAC,n_GTAC,n_TTAC,n_AACC,n_CACC,n_GACC,n_TACC,n_ACCC,n_CCCC,n_GCCC,n_TCCC,n_AGCC,n_CGCC,n_GGCC,n_TGCC,n_ATCC,n_CTCC,n_GTCC,n_TTCC,n_AAGC,n_CAGC,n_GAGC,n_TAGC,n_ACGC,n_CCGC,n_GCGC,n_TCGC,n_AGGC,n_CGGC,n_GGGC,n_TGGC,n_ATGC,n_CTGC,n_GTGC,n_TTGC,n_AATC,n_CATC,n_GATC,n_TATC,n_ACTC,n_CCTC,n_GCTC,n_TCTC,n_AGTC,n_CGTC,n_GGTC,n_TGTC,n_ATTC,n_CTTC,n_GTTC,n_TTTC,n_AAAG,n_CAAG,n_GAAG,n_TAAG,n_ACAG,n_CCAG,n_GCAG,n_TCAG,n_AGAG,n_CGAG,n_GGAG,n_TGAG,n_ATAG,n_CTAG,n_GTAG,n_TTAG,n_AACG,n_CACG,n_GACG,n_TACG,n_ACCG,n_CCCG,n_GCCG,n_TCCG,n_AGCG,n_CGCG,n_GGCG,n_TGCG,n_ATCG,n_CTCG,n_GTCG,n_TTCG,n_AAGG,n_CAGG,n_GAGG,n_TAGG,n_ACGG,n_CCGG,n_GCGG,n_TCGG,n_AGGG,n_CGGG,n_GGGG,n_TGGG,n_ATGG,n_CTGG,n_GTGG,n_TTGG,n_AATG,n_CATG,n_GATG,n_TATG,n_ACTG,n_CCTG,n_GCTG,n_TCTG,n_AGTG,n_CGTG,n_GGTG,n_TGTG,n_ATTG,n_CTTG,n_GTTG,n_TTTG,n_AAAT,n_CAAT,n_GAAT,n_TAAT,n_ACAT,n_CCAT,n_GCAT,n_TCAT,n_AGAT,n_CGAT,n_GGAT,n_TGAT,n_ATAT,n_CTAT,n_GTAT,n_TTAT,n_AACT,n_CACT,n_GACT,n_TACT,n_ACCT,n_CCCT,n_GCCT,n_TCCT,n_AGCT,n_CGCT,n_GGCT,n_TGCT,n_ATCT,n_CTCT,n_GTCT,n_TTCT,n_AAGT,n_CAGT,n_GAGT,n_TAGT,n_ACGT,n_CCGT,n_GCGT,n_TCGT,n_AGGT,n_CGGT,n_GGGT,n_TGGT,n_ATGT,n_CTGT,n_GTGT,n_TTGT,n_AATT,n_CATT,n_GATT,n_TATT,n_ACTT,n_CCTT,n_GCTT,n_TCTT,n_AGTT,n_CGTT,n_GGTT,n_TGTT,n_ATTT,n_CTTT,n_GTTT,n_TTTT,
                    mu_AAAA,mu_CAAA,mu_GAAA,mu_TAAA,mu_ACAA,mu_CCAA,mu_GCAA,mu_TCAA,mu_AGAA,mu_CGAA,mu_GGAA,mu_TGAA,mu_ATAA,mu_CTAA,mu_GTAA,mu_TTAA,mu_AACA,mu_CACA,mu_GACA,mu_TACA,mu_ACCA,mu_CCCA,mu_GCCA,mu_TCCA,mu_AGCA,mu_CGCA,mu_GGCA,mu_TGCA,mu_ATCA,mu_CTCA,mu_GTCA,mu_TTCA,mu_AAGA,mu_CAGA,mu_GAGA,mu_TAGA,mu_ACGA,mu_CCGA,mu_GCGA,mu_TCGA,mu_AGGA,mu_CGGA,mu_GGGA,mu_TGGA,mu_ATGA,mu_CTGA,mu_GTGA,mu_TTGA,mu_AATA,mu_CATA,mu_GATA,mu_TATA,mu_ACTA,mu_CCTA,mu_GCTA,mu_TCTA,mu_AGTA,mu_CGTA,mu_GGTA,mu_TGTA,mu_ATTA,mu_CTTA,mu_GTTA,mu_TTTA,mu_AAAC,mu_CAAC,mu_GAAC,mu_TAAC,mu_ACAC,mu_CCAC,mu_GCAC,mu_TCAC,mu_AGAC,mu_CGAC,mu_GGAC,mu_TGAC,mu_ATAC,mu_CTAC,mu_GTAC,mu_TTAC,mu_AACC,mu_CACC,mu_GACC,mu_TACC,mu_ACCC,mu_CCCC,mu_GCCC,mu_TCCC,mu_AGCC,mu_CGCC,mu_GGCC,mu_TGCC,mu_ATCC,mu_CTCC,mu_GTCC,mu_TTCC,mu_AAGC,mu_CAGC,mu_GAGC,mu_TAGC,mu_ACGC,mu_CCGC,mu_GCGC,mu_TCGC,mu_AGGC,mu_CGGC,mu_GGGC,mu_TGGC,mu_ATGC,mu_CTGC,mu_GTGC,mu_TTGC,mu_AATC,mu_CATC,mu_GATC,mu_TATC,mu_ACTC,mu_CCTC,mu_GCTC,mu_TCTC,mu_AGTC,mu_CGTC,mu_GGTC,mu_TGTC,mu_ATTC,mu_CTTC,mu_GTTC,mu_TTTC,mu_AAAG,mu_CAAG,mu_GAAG,mu_TAAG,mu_ACAG,mu_CCAG,mu_GCAG,mu_TCAG,mu_AGAG,mu_CGAG,mu_GGAG,mu_TGAG,mu_ATAG,mu_CTAG,mu_GTAG,mu_TTAG,mu_AACG,mu_CACG,mu_GACG,mu_TACG,mu_ACCG,mu_CCCG,mu_GCCG,mu_TCCG,mu_AGCG,mu_CGCG,mu_GGCG,mu_TGCG,mu_ATCG,mu_CTCG,mu_GTCG,mu_TTCG,mu_AAGG,mu_CAGG,mu_GAGG,mu_TAGG,mu_ACGG,mu_CCGG,mu_GCGG,mu_TCGG,mu_AGGG,mu_CGGG,mu_GGGG,mu_TGGG,mu_ATGG,mu_CTGG,mu_GTGG,mu_TTGG,mu_AATG,mu_CATG,mu_GATG,mu_TATG,mu_ACTG,mu_CCTG,mu_GCTG,mu_TCTG,mu_AGTG,mu_CGTG,mu_GGTG,mu_TGTG,mu_ATTG,mu_CTTG,mu_GTTG,mu_TTTG,mu_AAAT,mu_CAAT,mu_GAAT,mu_TAAT,mu_ACAT,mu_CCAT,mu_GCAT,mu_TCAT,mu_AGAT,mu_CGAT,mu_GGAT,mu_TGAT,mu_ATAT,mu_CTAT,mu_GTAT,mu_TTAT,mu_AACT,mu_CACT,mu_GACT,mu_TACT,mu_ACCT,mu_CCCT,mu_GCCT,mu_TCCT,mu_AGCT,mu_CGCT,mu_GGCT,mu_TGCT,mu_ATCT,mu_CTCT,mu_GTCT,mu_TTCT,mu_AAGT,mu_CAGT,mu_GAGT,mu_TAGT,mu_ACGT,mu_CCGT,mu_GCGT,mu_TCGT,mu_AGGT,mu_CGGT,mu_GGGT,mu_TGGT,mu_ATGT,mu_CTGT,mu_GTGT,mu_TTGT,mu_AATT,mu_CATT,mu_GATT,mu_TATT,mu_ACTT,mu_CCTT,mu_GCTT,mu_TCTT,mu_AGTT,mu_CGTT,mu_GGTT,mu_TGTT,mu_ATTT,mu_CTTT,mu_GTTT,mu_TTTT,
                    sig_AAAA,sig_CAAA,sig_GAAA,sig_TAAA,sig_ACAA,sig_CCAA,sig_GCAA,sig_TCAA,sig_AGAA,sig_CGAA,sig_GGAA,sig_TGAA,sig_ATAA,sig_CTAA,sig_GTAA,sig_TTAA,sig_AACA,sig_CACA,sig_GACA,sig_TACA,sig_ACCA,sig_CCCA,sig_GCCA,sig_TCCA,sig_AGCA,sig_CGCA,sig_GGCA,sig_TGCA,sig_ATCA,sig_CTCA,sig_GTCA,sig_TTCA,sig_AAGA,sig_CAGA,sig_GAGA,sig_TAGA,sig_ACGA,sig_CCGA,sig_GCGA,sig_TCGA,sig_AGGA,sig_CGGA,sig_GGGA,sig_TGGA,sig_ATGA,sig_CTGA,sig_GTGA,sig_TTGA,sig_AATA,sig_CATA,sig_GATA,sig_TATA,sig_ACTA,sig_CCTA,sig_GCTA,sig_TCTA,sig_AGTA,sig_CGTA,sig_GGTA,sig_TGTA,sig_ATTA,sig_CTTA,sig_GTTA,sig_TTTA,sig_AAAC,sig_CAAC,sig_GAAC,sig_TAAC,sig_ACAC,sig_CCAC,sig_GCAC,sig_TCAC,sig_AGAC,sig_CGAC,sig_GGAC,sig_TGAC,sig_ATAC,sig_CTAC,sig_GTAC,sig_TTAC,sig_AACC,sig_CACC,sig_GACC,sig_TACC,sig_ACCC,sig_CCCC,sig_GCCC,sig_TCCC,sig_AGCC,sig_CGCC,sig_GGCC,sig_TGCC,sig_ATCC,sig_CTCC,sig_GTCC,sig_TTCC,sig_AAGC,sig_CAGC,sig_GAGC,sig_TAGC,sig_ACGC,sig_CCGC,sig_GCGC,sig_TCGC,sig_AGGC,sig_CGGC,sig_GGGC,sig_TGGC,sig_ATGC,sig_CTGC,sig_GTGC,sig_TTGC,sig_AATC,sig_CATC,sig_GATC,sig_TATC,sig_ACTC,sig_CCTC,sig_GCTC,sig_TCTC,sig_AGTC,sig_CGTC,sig_GGTC,sig_TGTC,sig_ATTC,sig_CTTC,sig_GTTC,sig_TTTC,sig_AAAG,sig_CAAG,sig_GAAG,sig_TAAG,sig_ACAG,sig_CCAG,sig_GCAG,sig_TCAG,sig_AGAG,sig_CGAG,sig_GGAG,sig_TGAG,sig_ATAG,sig_CTAG,sig_GTAG,sig_TTAG,sig_AACG,sig_CACG,sig_GACG,sig_TACG,sig_ACCG,sig_CCCG,sig_GCCG,sig_TCCG,sig_AGCG,sig_CGCG,sig_GGCG,sig_TGCG,sig_ATCG,sig_CTCG,sig_GTCG,sig_TTCG,sig_AAGG,sig_CAGG,sig_GAGG,sig_TAGG,sig_ACGG,sig_CCGG,sig_GCGG,sig_TCGG,sig_AGGG,sig_CGGG,sig_GGGG,sig_TGGG,sig_ATGG,sig_CTGG,sig_GTGG,sig_TTGG,sig_AATG,sig_CATG,sig_GATG,sig_TATG,sig_ACTG,sig_CCTG,sig_GCTG,sig_TCTG,sig_AGTG,sig_CGTG,sig_GGTG,sig_TGTG,sig_ATTG,sig_CTTG,sig_GTTG,sig_TTTG,sig_AAAT,sig_CAAT,sig_GAAT,sig_TAAT,sig_ACAT,sig_CCAT,sig_GCAT,sig_TCAT,sig_AGAT,sig_CGAT,sig_GGAT,sig_TGAT,sig_ATAT,sig_CTAT,sig_GTAT,sig_TTAT,sig_AACT,sig_CACT,sig_GACT,sig_TACT,sig_ACCT,sig_CCCT,sig_GCCT,sig_TCCT,sig_AGCT,sig_CGCT,sig_GGCT,sig_TGCT,sig_ATCT,sig_CTCT,sig_GTCT,sig_TTCT,sig_AAGT,sig_CAGT,sig_GAGT,sig_TAGT,sig_ACGT,sig_CCGT,sig_GCGT,sig_TCGT,sig_AGGT,sig_CGGT,sig_GGGT,sig_TGGT,sig_ATGT,sig_CTGT,sig_GTGT,sig_TTGT,sig_AATT,sig_CATT,sig_GATT,sig_TATT,sig_ACTT,sig_CCTT,sig_GCTT,sig_TCTT,sig_AGTT,sig_CGTT,sig_GGTT,sig_TGTT,sig_ATTT,sig_CTTT,sig_GTTT,
                    sig_TTTT)
                    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s
                    )
                    """
                # 执行 SQL 查询
                cursor.execute(sql, data_list)
            # 提交事务
            conn.commit()


        except ValueError:
            print("输入的数据格式错误，请重新输入。")

        except pymysql.Error as e:
            print(f"发生数据库错误: {e}")
            # 发生错误时回滚事务
            conn.rollback()

        finally:
            # 关闭连接
            conn.close()

def store_data(VersionID, UuID, VirusID, accession, version, molecule_type, source, topo, length, Whence):
    try:
        # 建立数据库连接
        conn = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='a1234567',
            db='learn'
        )
        # 创建一个游标对象，用于与数据库交互
        cursor = conn.cursor()

        # SQL查询语句，用于将数据插入表中
        sql = "INSERT INTO VirusInfo (VersionID,UuID,VirusID,Access, Version, MoleculeType, Source, Topo, Length,Whence) VALUES (%s,%s,  %s, %s, %s, %s, %s, %s, %s, %s)"

        # 执行带有来自函数的数据的SQL查询
        cursor.execute(sql,
                       (VersionID, UuID, VirusID, accession, version, molecule_type, source, topo, length, Whence))

        # 提交更改到数据库
        conn.commit()
        print(f"{accession} Info数据插入成功！")
    except Exception as e:
        # 如果发生错误，回滚更改
        conn.rollback()
        print("插入数据时发生错误:", e)
    finally:
        # 关闭游标和连接
        cursor.close()
        conn.close()


def store_spider_data(VersionID, UuID, VirusID, accession, version, molecule_type, source, topo, length, order,family,subfamily,genus, Whence):
    try:
        # 建立数据库连接
        conn = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='a1234567',
            db='learn'
        )
        # 创建一个游标对象，用于与数据库交互
        cursor = conn.cursor()

        # SQL查询语句，用于将数据插入表中
        sql = "INSERT INTO VirusInfo (VersionID,UuID,VirusID,Access, Version, MoleculeType, Source, Topo, Length,`Order`,Family,SubFamily,Genus,Whence) VALUES (%s,%s,%s,%s,%s,%s,  %s, %s, %s, %s, %s, %s, %s, %s)"

        # 执行带有来自函数的数据的SQL查询
        cursor.execute(sql,
                       (VersionID, UuID, VirusID, accession, version, molecule_type, source, topo, length, order,family,subfamily,genus,
                        Whence))

        # 提交更改到数据库
        conn.commit()
        print(f"{version}  Info inserted")
    except Exception as e:
        # 如果发生错误，回滚更改
        conn.rollback()
        print("插入数据时发生错误:", e)
    finally:
        # 关闭游标和连接
        cursor.close()
        conn.close()


def check_Version(NCBI_ID):

    try:
        # 建立数据库连接
        conn = pymysql.connect(
            host='localhost',
            port=3306,
            user='root',
            password='a1234567',
            db='learn'
        )

        # 创建游标对象
        cursor = conn.cursor()

        # 查询语句，检查VirusIndex列中是否已经包含i值
        sql = "SELECT VirusID FROM VirusInfo WHERE Version = %s"
        cursor.execute(sql, (NCBI_ID,))
        result = cursor.fetchone()

        # 如果结果不为空，表示已经存在该值，直接返回
        if result:
            print(f"{NCBI_ID} 已存在，跳过...")
            return True
        else:
            print(f"{NCBI_ID} 获取中...")
            return False

    except Exception as e:
        print("检查VirusIndex时发生错误:", e)
        return False

    finally:
        # 关闭游标和连接
        cursor.close()
        conn.close()


def random_sleep(min_sleep, max_sleep):
    # 生成随机的睡眠时间
    sleep_time = random.randint(min_sleep, max_sleep)
    print(f"随机 sleep {sleep_time} 秒\n")
    time.sleep(sleep_time)
    return sleep_time


def generate_unique_id():
    unique_id = str(uuid.uuid4())  # 使用 uuid4 方法生成随机唯一标识符
    return unique_id
