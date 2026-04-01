import time
from spider_selenium import get_NC_html_content_linux, save_NC_html_content, get_fasta_html_content, save_fasta_html_content
from spider_parse import extract_fasta_in_NC, extract_fasta_in_fasta, extract_order, extract_db_link, \
    extract_length, extract_length, extract_topo, extract_accession, extract_family, extract_subfamily, extract_genus, \
    extract_version, extract_molecule_type, extract_source
from spider_store import store_data, store_spider_data, check_Version, random_sleep, generate_unique_id,Insert
from natural_vector import calculate_kmer_natural_vector
from Read_AllNuclMetadata import read_allNuclMetadata_accession
from output_time import outputtime


def main():
    """
        主函数

        参数：
        insert_nums : 本次循环插入数据的数量
        start_time:程序开始时间 用于计时
        sleep_times:休眠时间，统计总共休眠时长


        """
    insert_nums = 0
    start_time = time.time()
    sleep_times = 0

    base_url = "https://www.ncbi.nlm.nih.gov/nuccore/"

    # Iterate over the first column using the generator
    for NCBI_ID in read_allNuclMetadata_accession():
        # Process the column data here (e.g., perform operations, store in a list, etc.)

        if check_Version(NCBI_ID):
            continue
        # url = base_url + "NC_" + f"{NC:06d}"
        url = base_url + NCBI_ID
        # 获取html
        #html_content = get_NC_html_content(url)
        
        html_content = get_NC_html_content_linux(url)
        # 保存html代码
        save_NC_html_content(html_content)

        # 调用函数获取数据
        accession = extract_accession(html_content)
        version = extract_version(html_content)
        molecule_type = extract_molecule_type(html_content)
        source = extract_source(html_content)
        topo = extract_topo(html_content)
        length = extract_length(html_content)
        db_link = extract_db_link(html_content)
        fasta_in_NC = extract_fasta_in_NC(html_content)
        order = extract_order(html_content)
        family = extract_family(html_content)
        subfamily = extract_subfamily(html_content)
        genus = extract_genus(html_content)

        # 转到fasta页面 获取 fasta
        if fasta_in_NC and len(fasta_in_NC) == int(length):
            fasta = fasta_in_NC.upper()

        else:
            print(f"转到fasta页面。fasta_length:{length}")

            fasta_html_content = get_NC_html_content_linux(base_url + version + "?report=fasta")

            fasta_in_fasta = extract_fasta_in_fasta(fasta_html_content)

            save_fasta_html_content(fasta_html_content)
            fasta = fasta_in_fasta
        # 如果报错 ValueError 继续运行下一条
        try:
            if len(fasta) != int(length):
                print(f"{NCBI_ID} len(fasta)!=int(length)")
                continue
        except Exception as ve:
            print(f"{NCBI_ID} 获取失败，下一条。。。")
            continue

        # 生成唯一码
        UuID = generate_unique_id()
        VirusID = "TT_NCBI_" + accession

        # Info 将数据存入数据库
        store_spider_data(2, UuID, VirusID, accession, version, molecule_type, source, topo, length, order, family,
                          subfamily, genus, 0)

        # natural_vector 计算并插入
        for k in range(1, 5):
            # 计算 natural_vector
            natural_vector = calculate_kmer_natural_vector(fasta, k)
            Insert(2, UuID, VirusID, k, natural_vector)
            print(f"{NCBI_ID}  {k}mer inserted")

        insert_nums += 1
        print(outputtime(),
              f" 已插入{insert_nums}条 耗时{round(time.time() - start_time, 1)} s,含 sleep {sleep_times} s ")
        if insert_nums > 300:
            break
        # sleep
        sleep_time = random_sleep(1, 2)
        sleep_times += sleep_time


if __name__ == '__main__':
    main()
