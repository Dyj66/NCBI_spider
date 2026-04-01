import re
from bs4 import BeautifulSoup


def extract_accession(html_content):
    match = re.search(r'NC_\d+', html_content)
    return match.group(0) if match else "未找到匹配项"


def extract_version(html_content):
    version_pattern = re.compile(r'VERSION\s+([\w.]+)')
    version_match = version_pattern.search(html_content)
    return version_match.group(1) if version_match else "Version not found"


def extract_molecule_type(html_content):
    # type_match = re.search(r'(\w+)\s+linear', html_content)
    # bp\s + ([A - Z]{3})\s + [a - z] *
    type_match = re.search(r'LOCUS\s+NC_[0-9]+\s+[0-9]+\s+bp\s+([a-z-A-Z]*)\s+[a-z]*\s+', html_content)

    return type_match.group(1) if type_match else "未找到"


def extract_source(html_content):
    source_pattern = re.compile(r'SOURCE\s+(.*?)\s+ORGANISM', re.DOTALL)
    source_match = source_pattern.search(html_content)
    return source_match.group(1) if source_match else "Source not found"


def extract_topo(html_content):
    linear_match = re.search(r'LOCUS\s+NC_[0-9]+\s+[0-9]+\s+bp\s+[a-z-A-Z]*\s+([a-z]*)\s+', html_content)
    return "linear" if linear_match else "未找到"


def extract_length(html_content):
    length_match = re.search(r'LOCUS\s+NC_[0-9]+\s+([0-9]+)\s+bp\s+[a-z-A-Z]*\s+[a-z]*\s+', html_content)
    return length_match.group(1) if length_match else "未找到"


def extract_db_link(html_content):
    dblink_match = re.search(r'DBLINK\s+\w+:\s+(.+)', html_content)
    return dblink_match.group(1) if dblink_match else "未找到"


def extract_fasta_in_NC(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    fastas = soup.find_all('span', class_='ff_line')
    fasta = ""
    for item in fastas:
        fasta += item.text.strip().replace(" ", "")
    if not fasta:
        return False
    else:
        return fasta


def extract_fasta_in_fasta(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    fastas = soup.find_all('pre')
    fasta = ""
    for item in fastas:
        fasta += item.text.strip().replace(" ", "")
    # 以换行符分割文本，获取第二个换行符后的部分
    lines = fasta.split("\n")[1:]

    # 将分割后的文本重新拼接，去掉换行符
    fasta = "".join(lines)

    if not fasta:
        return "fasta 未找到"
    else:
        return fasta


def extract_order(html_content):
    orders = ['Methanobavirales', 'Cremevirales', 'Nodamuvirales', 'Stellavirales', 'Mononegavirales', 'Coyopavirales',
              'Blubervirales', 'Recrevirales', 'Sepolyvirales', 'Bunyavirales', 'Norzivirales', 'Muvirales',
              'Belfryvirales', 'Hepelivirales', 'Herpesvirales', 'Articulavirales', 'Amarillovirales',
              'Priklausovirales',
              'Durnavirales', 'Kirjokansivirales', 'Atroposvirales', 'Imitervirales', 'Kalamavirales', 'Rohanvirales',
              'Ligamenvirales', 'Thumleimavirales', 'Martellivirales', 'Orthopolintovirales', 'Tolivirales',
              'Jingchuvirales', 'Polivirales', 'Lautamovirales', 'Nidovirales', 'Algavirales', 'Ourlivirales',
              'Crassvirales', 'Wolframvirales', 'Mindivirales', 'Yadokarivirales', 'Tubulavirales', 'Ghabrivirales',
              'Vinavirales', 'Baphyvirales', 'Reovirales', 'Lefavirales', 'Tymovirales', 'Rivendellvirales',
              'Haloruvirales', 'Primavirales', 'Pimascovirales', 'Zurhausenvirales', 'Picornavirales', 'Petitvirales',
              'Patatavirales', 'Ortervirales', 'Cirlivirales', 'Asfuvirales', 'Cryppavirales', 'Piccovirales',
              'Nakonvirales', 'Mulpavirales', 'Maximonvirales', 'Goujianvirales', 'Rowavirales', 'Chitovirales',
              'Juravirales', 'Halopanivirales', 'Sobelivirales', 'Timlovirales', 'Magrovirales', 'Serpentovirales',
              'Geplafuvirales']

    # 使用正则表达式匹配ORGANISM部分
    organism_match = re.search(r'ORGANISM\s*<a href=".*</a>[\s]*([a-zA-Z;\s1-9]*).\sREFERENCE', html_content)
    if organism_match:
        organism = organism_match.group(1)
    else:
        return ""  # 如果未匹配到ORGANISM部分，返回空字符串

    # 使用正则表达式匹配英文单词部分
    words = re.findall(r'\b[A-Za-z]+\b', organism)

    # 初始化匹配单词语字符串
    matching_words_str = ""

    # 遍历单词列表，检查是否与给定词列表中的词语匹配
    for word in words:
        if word in orders:
            matching_words_str += word + " "

    return matching_words_str.strip()  # 去除末尾的空格


def extract_family(html_content):
    family_list = ['Nyamiviridae', 'Hantaviridae', 'Hepeviridae', 'Polyomaviridae', 'Metaviridae', 'Tectiviridae',
                   'Adenoviridae',
                   'Halspiviridae', 'Assiduviridae', 'Yaraviridae', 'Nanoviridae', 'Metaxyviridae', 'Tymoviridae',
                   'Spinareoviridae',
                   'Discoviridae', 'Crevaviridae', 'Bidnaviridae', 'Autographiviridae', 'Rhodogtaviriformidae',
                   'Mitoviridae',
                   'Cystoviridae', 'Microviridae', 'Iflaviridae', 'Endornaviridae', 'Phenuiviridae', 'Simuloviridae',
                   'Xinmoviridae',
                   'Fuselloviridae', 'Tobaniviridae', 'Itzamnaviridae', 'Phasmaviridae', 'Family', 'Haloferuviridae',
                   'Molycolviridae',
                   'Salasmaviridae', 'Tombusviridae', 'Suolaviridae', 'Virgaviridae', 'Allomimiviridae',
                   'Leisingerviridae',
                   'Amnoonviridae', 'Sinhaliviridae', 'Geminiviridae', 'Sunviridae', 'Peribunyaviridae',
                   'Alvernaviridae',
                   'Arenbergviridae', 'Vilmaviridae', 'Grimontviridae', 'Polymycoviridae', 'Wupedeviridae',
                   'Orlajensenviridae',
                   'Kyanoviridae', 'Pyrstoviridae', 'Ahpuchviridae', 'Amesuviridae', 'Straboviridae', 'Coronaviridae',
                   'Aliusviridae',
                   'Hadakaviridae', 'Pungoviridae', 'Parvoviridae', 'Hytrosaviridae', 'Guttaviridae', 'Fimoviridae',
                   'Betaflexiviridae',
                   'Thaspiviridae', 'Closteroviridae', 'Tulasviridae', 'Marnaviridae', 'Carmotetraviridae',
                   'Quadriviridae',
                   'Mononiviridae', 'Narnaviridae', 'Olifoviridae', 'Mesyanzhinovviridae', 'Barnaviridae',
                   'Ovaliviridae',
                   'Speroviridae',
                   'Medioniviridae', 'Gresnaviridae', 'Baculoviridae', 'Artoviridae', 'Helgolandviridae',
                   'Curvulaviridae',
                   'Schizomimiviridae', 'Shortaselviridae', 'Myriaviridae', 'Leishbuviridae', 'Suoliviridae',
                   'Kolmioviridae',
                   'Iridoviridae', 'Plasmaviridae', 'Mayoviridae', 'Hypoviridae', 'Alternaviridae', 'Corticoviridae',
                   'Mesomimiviridae',
                   'Nenyaviridae', 'Soleiviridae', 'Ungulaviridae', 'Rhabdoviridae', 'Adintoviridae', 'Roniviridae',
                   'Smacoviridae',
                   'Paulinoviridae', 'Togaviridae', 'Lavidaviridae', 'Clavaviridae', 'Totiviridae', 'Graaviviridae',
                   'Aliceevansviridae',
                   'Ampullaviridae', 'Yueviridae', 'Astroviridae', 'Chaseviridae', 'Orthoherpesviridae', 'Duneviridae',
                   'Drexlerviridae',
                   'Madisaviridae', 'Winoviridae', 'Noraviridae', 'Malacoherpesviridae', 'Yanlukaviridae',
                   'Yadokariviridae',
                   'Forsetiviridae', 'Halomagnusviridae', 'Ackermannviridae', 'Abyssoviridae', 'Megabirnaviridae',
                   'Ekchuahviridae',
                   'Steigviridae', 'Tristromaviridae', 'Druskaviridae', 'Schitoviridae', 'Ascoviridae',
                   'Portogloboviridae',
                   'Spiraviridae', 'Pleolipoviridae', 'Rountreeviridae', 'Picobirnaviridae', 'Arteriviridae',
                   'Solemoviridae',
                   'Birnaviridae', 'Solspiviridae', 'Vilyaviridae', 'Naryaviridae', 'Tosoviridae', 'Aspiviridae',
                   'Fredfastierviridae',
                   'Circoviridae', 'Sarthroviridae', 'Vertoviridae', 'Intestiviridae', 'Euroniviridae', 'Mimiviridae',
                   'Poxviridae',
                   'Lipothrixviridae', 'Avsunviroidae', 'Autolykiviridae', 'Naomviridae', 'Sedoreoviridae',
                   'Chaacviridae',
                   'Nudiviridae',
                   'Anelloviridae', 'Asfarviridae', 'Alphatetraviridae', 'Pseudoviridae', 'Arenaviridae', 'Nimaviridae',
                   'Dicistroviridae', 'Mamonoviridae', 'Sphaerolipoviridae', 'Pootjesviridae', 'Phycodnaviridae',
                   'Alphaflexiviridae',
                   'Qinviridae', 'Nairoviridae', 'Redondoviridae', 'Brachygtaviriformidae', 'Kleczkowskaviridae',
                   'Pachyviridae',
                   'Mesoniviridae', 'Peduoviridae', 'Rudiviridae', 'Permutotetraviridae', 'Nodaviridae',
                   'Demerecviridae',
                   'Bornaviridae',
                   'Paramyxoviridae', 'Polydnaviriformidae', 'Bartogtaviriformidae', 'Lispiviridae', 'Steitzviridae',
                   'Orthomyxoviridae',
                   'Chuviridae', 'Retroviridae', 'Bicaudaviridae', 'Pospiviroidae', 'Filoviridae', 'Papillomaviridae',
                   'Matonaviridae',
                   'Anaerodiviridae', 'Natareviridae', 'Hafunaviridae', 'Cruliviridae', 'Bacilladnaviridae',
                   'Crepuscuviridae',
                   'Finnlakeviridae', 'Duinviridae', 'Potyviridae', 'Partitiviridae', 'Cremegaviridae', 'Ahmunviridae',
                   'Flaviviridae',
                   'Fusariviridae', 'Kitaviridae', 'Blumeviridae', 'Nanhypoviridae', 'Hepadnaviridae',
                   'Deltaflexiviridae',
                   'Marseilleviridae', 'Alphasatellitidae', 'Aggregaviridae', 'Plectroviridae', 'Skuldviridae',
                   'Zobellviridae',
                   'Pneumoviridae', 'Turriviridae', 'Atkinsviridae', 'Matshushitaviridae', 'Alloherpesviridae',
                   'Mypoviridae',
                   'Verdandiviridae', 'Genomoviridae', 'Yangangviridae', 'Aoguangviridae', 'Globuloviridae',
                   'Guelinviridae',
                   'Inoviridae', 'Gammaflexiviridae', 'Amalgaviridae', 'Secoviridae', 'Botourmiaviridae',
                   'Casjensviridae',
                   'Mymonaviridae', 'Fervensviridae', 'Bromoviridae', 'Belpaoviridae', 'Polycipiviridae',
                   'Fiersviridae',
                   'Saparoviridae',
                   'Herelleviridae', 'Picornaviridae', 'Tospoviridae', 'Pervagoviridae', 'Chrysoviridae',
                   'Tolecusatellitidae',
                   'Zierdtviridae', 'Benyviridae', 'Nanghoshaviridae', 'Caulimoviridae', 'Solinviviridae',
                   'Caliciviridae',
                   'Stanwilliamsviridae']

    # 使用正则表达式匹配ORGANISM部分
    organism_match = re.search(r'ORGANISM\s*<a href=".*</a>[\s]*([a-zA-Z;\s1-9]*).\sREFERENCE', html_content)
    if organism_match:
        organism = organism_match.group(1)
    else:
        return ""  # 如果未匹配到ORGANISM部分，返回空字符串

    # 使用正则表达式匹配英文单词部分
    words = re.findall(r'\b[A-Za-z]+\b', organism)

    # 初始化匹配单词语字符串
    matching_words_str = ""

    # 遍历单词列表，检查是否与给定词列表中的词语匹配
    for word in words:
        if word in family_list:
            matching_words_str += word + " "

    return matching_words_str.strip()  # 去除末尾的空格


def extract_subfamily(html_content):
    subfamily_list = ['Northropvirinae', 'Hexponivirinae', 'Paavivirinae', 'Betairidovirinae', 'Krylovirinae',
                      'Queuovirinae', 'Beephvirinae', 'Twortvirinae', 'Bastillevirinae', 'Rabinowitzvirinae',
                      'Parvovirinae', 'Zealarterivirinae', 'Deejayvirinae', 'Ermolyevavirinae', 'Doltivirinae',
                      'Spounavirinae', 'Firstpapillomavirinae', 'Comovirinae', 'Oafivirinae', 'Molineuxvirinae',
                      'Emmerichvirinae', 'Kodimesavirinae', 'Enquatrovirinae', 'Tiamatvirinae', 'Gclasvirinae',
                      'Emilbogenvirinae', 'Becregavirinae', 'Chordopoxvirinae', 'Mccleskeyvirinae', 'Colwellvirinae',
                      'Torovirinae', 'Obtuvirinae', 'Cvivirinae', 'Orthohepevirinae', 'Rodepovirinae', 'Nclasvirinae',
                      'Gokushovirinae', 'Andrewesvirinae', 'Ruthgordonvirinae', 'Serpentovirinae',
                      'Pelczarvirinae', 'Pontosvirinae', 'Calvusvirinae', 'Crocarterivirinae', 'Heroarterivirinae',
                      'Simarterivirinae', 'Rothmandenesvirinae', 'Corkvirinae', 'Mammantavirinae', 'Okabevirinae',
                      'Gordonclarkvirinae', 'Gammaherpesvirinae', 'Stephanstirmvirinae', 'Trivirinae', 'Lclasvirinae',
                      'Azeevirinae', 'Pclasvirinae', 'Andregratiavirinae', 'Ceeclamvirinae', 'Secondpapillomavirinae',
                      'Ounavirinae', 'Aglimvirinae', 'Parahepevirinae', 'Medionivirinae', 'Tempevirinae', 'Cobavirinae',
                      'Boydwoodruffvirinae', 'Eekayvirinae', 'Arquatrovirinae', 'Nymbaxtervirinae', 'Erskinevirinae',
                      'Okanivirinae', 'Petromoalphasatellitinae', 'Nanoalphasatellitinae', 'Orthoparamyxovirinae',
                      'Equarterivirinae', 'Rhodovirinae', 'Gochnauervirinae', 'Repantavirinae', 'Cleopatravirinae',
                      'Brockvirinae', 'Guernseyvirinae', 'Eucampyvirinae', 'Boorivirinae', 'Vequintavirinae',
                      'Humphriesvirinae', 'Beaumontvirinae', 'Regressovirinae', 'Densovirinae', 'Remotovirinae',
                      'Mclasvirinae', 'Staniewskivirinae', 'Actantavirinae', 'Chebruvirinae', 'Gammarhabdovirinae',
                      'Toshachvirinae', 'Mononivirinae', 'Tunavirinae', 'Alphaherpesvirinae', 'Dolichocephalovirinae',
                      'Metaparamyxovirinae', 'Chimanivirinae', 'Heptrevirinae', 'Bearivirinae', 'Sepvirinae',
                      'Migulavirinae', 'Geminialphasatellitinae', 'Aliimimivirinae', 'Nefertitivirinae',
                      'Alphairidovirinae', 'Bronfenbrennervirinae', 'Sarlesvirinae', 'Tatarstanvirinae',
                      'Bradleyvirinae', 'Bullavirinae', 'Variarterivirinae', 'Weiservirinae', 'Reternivirinae',
                      'Megamimivirinae', 'Coarsevirinae', 'Gracegardnervirinae', 'Fuhrmanvirinae', 'Ceronivirinae',
                      'Orthocoronavirinae', 'Subfamily', 'Agantavirinae', 'Trabyvirinae', 'Braunvirinae',
                      'Churivirinae', 'Skryabinvirinae', 'Piscanivirinae', 'Betaherpesvirinae', 'Joanripponvirinae',
                      'Letovirinae', 'Tevenvirinae', 'Melnykvirinae', 'Markadamsvirinae', 'Gutmannvirinae',
                      'Rogunavirinae', 'Gorgonvirinae', 'Loccivirinae', 'Rakietenvirinae', 'Metotonivirinae',
                      'Iiscvirinae', 'Bclasvirinae', 'Denniswatsonvirinae', 'Asinivirinae', 'Langleyhallvirinae',
                      'Twarogvirinae', 'Gofosavirinae', 'Hamaparvovirinae', 'Rubulavirinae', 'Studiervirinae',
                      'Deeyouvirinae', 'Demetervirinae', 'Tybeckvirinae', 'Betarhabdovirinae', 'Quinvirinae',
                      'Hyporhamsavirinae', 'Loutivirinae', 'Uncouvirinae', 'Orthoretrovirinae', 'Jasinkavirinae',
                      'Menanivirinae', 'Azeredovirinae', 'Slopekvirinae', 'Caphthovirinae', 'Pitovirinae',
                      'Ensavirinae', 'Entomopoxvirinae', 'Crudevirinae', 'Beijerinckvirinae', 'Hendrixvirinae',
                      'Procedovirinae', 'Spumaretrovirinae', 'Sejongvirinae', 'Mccorquodalevirinae', 'Dclasvirinae',
                      'Alpharhabdovirinae', 'Klosneuvirinae', 'Picovirinae', 'Kantovirinae', 'Avulavirinae']

    # 使用正则表达式匹配ORGANISM部分
    organism_match = re.search(r'ORGANISM\s*<a href=".*</a>[\s]*([a-zA-Z;\s1-9]*).\sREFERENCE', html_content)
    if organism_match:
        organism = organism_match.group(1)
    else:
        return ""  # 如果未匹配到ORGANISM部分，返回空字符串

    # 使用正则表达式匹配英文单词部分
    words = re.findall(r'\b[A-Za-z]+\b', organism)

    # 初始化匹配单词语字符串
    matching_words_str = ""

    # 遍历单词列表，检查是否与给定词列表中的词语匹配
    for word in words:
        if word in subfamily_list:
            matching_words_str += word + " "

    return matching_words_str.strip()  # 去除末尾的空格


def extract_genus(html_content):
    genus_list = ['Bracchivirus', 'Dalettorquevirus', 'Divavirus', 'Abakapovirus', 'Nohelivirus', 'Usmuvirus',
                  'Ormalvirus', 'Turrinivirus', 'Ayohtrevirus', 'Hemipivirus', 'Nuihimevirus', 'Synodonvirus',
                  'Betaentomopoxvirus', 'Charybnivirus', 'Kusarnavirus', 'Halcalevirus', 'Cilevirus', 'Lentinuvirus',
                  'Kukrinivirus', 'Rohelivirus', 'Ceetrepovirus', 'Litunavirus', 'Enchivirus', 'Omegapapillomavirus',
                  'Buhdavirus', 'Rosemountvirus', 'Etaarterivirus', 'Ichonovirus', 'Botrexvirus', 'Pelagivirus',
                  'Phutvirus', 'Lomnativirus', 'Iflavirus', 'Nihlwovirus', 'Rheavirus', 'Alphaportoglobovirus',
                  'Roymovirus', 'Deltaentomopoxvirus', 'Slopekvirus', 'Bahnicevirus', 'Youngvirus', 'Thehlovirus',
                  'Ollusvirus', 'Yaravirus', 'Laroyevirus', 'Felsduovirus', 'Aberdnavirus', 'Loslovirus',
                  'Octobienvirus', 'Northamptonvirus', 'Gulmivirus', 'Anidravirus', 'Moomoovirus', 'Paundecimvirus',
                  'Muromegalovirus', 'Diydovirus', 'Circovirus', 'Albetovirus', 'Whiflysatellite', 'Sugarlandvirus',
                  'Skulduggeryvirus', 'Bostasmacovirus', 'Danipivirus', 'Dendoorenvirus', 'Hepacivirus', 'Halohivirus',
                  'Pukovnikvirus', 'Thamnovirus', 'Siniperhavirus', 'Betachrysovirus', 'Felixounavirus', 'Colneyvirus',
                  'Triavirus', 'Myunavirus', 'Mosugukvirus', 'Fattrevirus', 'Dyoomegapapillomavirus',
                  'Zayintorquevirus', 'Haloferacalesvirus', 'Betapleolipovirus', 'Dyodeltapapillomavirus', 'Iaduovirus',
                  'Hysdruvirus', 'Kahnayevirus', 'Varicosavirus', 'Scuticavirus', 'Tralespevirus', 'Chahsmivirus',
                  'Puhrivirus', 'Celavirus', 'Kunsagivirus', 'Clawzvirus', 'Bernalvirus', 'Gorodievirus',
                  'Hahkesevirus', 'Nevevirus', 'Gemyduguivirus', 'Chipapillomavirus', 'Winunavirus', 'Leocovirus',
                  'Norwavirus', 'Denisevirus', 'Higrevirus', 'Carlavirus', 'Ahphunavirus', 'Tigrvirus',
                  'Orthorubulavirus', 'Hungariovirus', 'Gamaleyavirus', 'Salmondvirus', 'Kungbxnavirus', 'Moonvirus',
                  'Aureusvirus', 'Paysduvirus', 'Gallivirus', 'Cetovirus', 'Harrisonvirus', 'Nickievirus',
                  'Hanrivervirus', 'Jerseyvirus', 'Paraavulavirus', 'Amigovirus', 'Banmivirus', 'Lentivirus',
                  'Sonalivirus', 'Matsuvirus', 'Boschuvirus', 'Sajorinivirus', 'Erythroparvovirus', 'Carltongylesvirus',
                  'Carmenvirus', 'Branisovskavirus', 'Coventryvirus', 'Frobavirus', 'Penintadodekavirus', 'Seybrovirus',
                  'Ferahgovirus', 'Lidleunavirus', 'Metamorphoovirus', 'Vicoquintavirus', 'Timshelvirus',
                  'Gajwadongvirus', 'Rhopapillomavirus', 'Alehndavirus', 'Beidivirus', 'Zybavirus', 'Lahexavirus',
                  'Megavirus', 'Bembunaquatrovirus', 'Cofodevirus', 'Samistivirus', 'Majavirus', 'Nauglamirvirus',
                  'Alohrdovirus', 'Serkorvirus', 'Sprivivirus', 'Oryzopoxvirus', 'Alphapaprhavirus', 'Hestiavirus',
                  'Staminivirus', 'Tanzavirus', 'Avisivirus', 'Hahdsevirus', 'Aumaivirus', 'Lyctovirus',
                  'Betalipothrixvirus', 'Yongloolinvirus', 'Lonfivirus', 'Tunavirus', 'Hagravirus', 'Vindevirus',
                  'Zetatorquevirus', 'Shapirovirus', 'Chuvivirus', 'Cardiovirus', 'Friunavirus', 'Olivavirus',
                  'Metforvirus', 'Vedamuthuvirus', 'Eurybiavirus', 'Zetavirus', 'Fahrmivirus', 'Monekavirus',
                  'Gemykibivirus', 'Psimevirus', 'Tupanvirus', 'Squirtyvirus', 'Bantamvirus', 'Bonnellvirus',
                  'Recovirus', 'Squashvirus', 'Fluruvirus', 'Daphniairidovirus', 'Deepoceanvirus', 'Ittyvirus',
                  'Lipsvirus', 'Macropopoxvirus', 'Febihevirus', 'Krylovvirus', 'Ludhianavirus', 'Pairvirus',
                  'Yoloswagvirus', 'Foturvirus', 'Voetvirus', 'Psavirus', 'Irrigatiovirus', 'Scindoambidensovirus',
                  'Apihcavirus', 'Rtpvirus', 'Affertcholeramvirus', 'Iotaarterivirus', 'Roslyckyvirus', 'Mycoreovirus',
                  'Chaoshanvirus', 'Roufvirus', 'Noxifervirus', 'Omegatetravirus', 'Harambevirus', 'Babuvirus',
                  'Owenocuvirus', 'Treiskappapapillomavirus', 'Montyvirus', 'Labyrnavirus', 'Foxborovirus',
                  'Pijolavirus', 'Poseidonvirus', 'Shebanavirus', 'Iotatorquevirus', 'Colecusatellite',
                  'Chunghsingvirus', 'Zicotriavirus', 'Gylbovirus', 'Atuphduovirus', 'Goslarvirus', 'Juiceboxvirus',
                  'Moabitevirus', 'Wakandavirus', 'Sinaivirus', 'Dibaevirus', 'Stockinghallvirus', 'Dinogtaviriform',
                  'Bruynoghevirus', 'Crocodylidpoxvirus', 'Moazamivirus', 'Shilevirus', 'Infratovirus', 'Tiilvirus',
                  'Bingvirus', 'Salterprovirus', 'Cotonvirus', 'Kelmasvirus', 'Arsyunavirus', 'Ampelovirus',
                  'Glincaevirus', 'Tropivirus', 'Ruegerigtaviriform', 'Sardinovirus', 'Chaovirus', 'Habenivirus',
                  'Kowinovirus', 'Betafusarivirus', 'Flagovirus', 'Reptarenavirus', 'Megalocytivirus', 'Jesfedecavirus',
                  'Stanholtvirus', 'Copiparvovirus', 'Thetabobvirus', 'Cyclitvirus', 'Menthavirus', 'Proboscivirus',
                  'Gifriavirus', 'Erimutivirus', 'Mahstovirus', 'Striwavirus', 'Orthohepadnavirus', 'Birdsnestvirus',
                  'Tombusvirus', 'Goettingenvirus', 'Restivirus', 'Anjalivirus', 'Fernvirus', 'Goodmanvirus',
                  'Arlivirus', 'Rohsdrivirus', 'Salemvirus', 'Stompelvirus', 'Coralvirus', 'Alphanemrhavirus',
                  'Alasvirus', 'Diorhovirus', 'Kirnavirus', 'Thomixvirus', 'Yuavirus', 'Invictavirus', 'Waukeshavirus',
                  'Fremauxvirus', 'Mykissvirus', 'Metapneumovirus', 'Roseolovirus', 'Sauletekiovirus',
                  'Etapolyomavirus', 'Bathrivirus', 'Pourcelvirus', 'Incheonvirus', 'Sophritavirus', 'Gorjumvirus',
                  'Corndogvirus', 'Barhavirus', 'Mingyongvirus', 'Rogerhendrixvirus', 'Nanovirus', 'Susfortunavirus',
                  'Brevihamaparvovirus', 'Shopitevirus', 'Hepatovirus', 'Sukhumvitvirus', 'Fishburnevirus',
                  'Alphanodavirus', 'Samuneavirus', 'Alphaendornavirus', 'Ryyoungvirus', 'Baylorvirus', 'Beetrevirus',
                  'Zhangqianvirus', 'Cebadecemvirus', 'Sunrhavirus', 'Berlinvirus', 'Kratosvirus', 'Slashvirus',
                  'Saclayvirus', 'Rubodvirus', 'Karamvirus', 'Tehuhdavirus', 'Ronodorvirus', 'Nimduovirus', 'Pienvirus',
                  'Firavirus', 'Pomovirus', 'Miltoncavirus', 'Mousrhavirus', 'Bastillevirus', 'Phleivirus',
                  'Andhasavirus', 'Hoplichthysvirus', 'Loessnervirus', 'Diresapivirus', 'Kobuvirus', 'Thetatorquevirus',
                  'Vespertilionpoxvirus', 'Orchidvirus', 'Ampunavirus', 'Certevirus', 'Subteminivirus', 'Suspvirus',
                  'Pepevirus', 'Betanecrovirus', 'Eyrevirus', 'Vesiculovirus', 'Gemytripvirus', 'Tequatrovirus',
                  'Emdodecavirus', 'Palantirivirus', 'Sansavirus', 'Dabirmavirus', 'Stonewallvirus', 'Sukuvirus',
                  'Certrevirus', 'Atadenovirus', 'Senquatrovirus', 'Cauhldivirus', 'Pontunivirus', 'Kratiovirus',
                  'Baoshanvirus', 'Detrevirus', 'Kappaarterivirus', 'Tandoganvirus', 'Myohalovirus', 'Fromanvirus',
                  'Hacavirus', 'Fussvirus', 'Ithacavirus', 'Emalynvirus', 'Zetaarterivirus', 'Perisivirus', 'Cosavirus',
                  'Sepunavirus', 'Mithrilvirus', 'Aurodevirus', 'Valinorvirus', 'Helsettvirus', 'Matervirus',
                  'Epsilonretrovirus', 'Bymovirus', 'Graikaemvirus', 'Yingvirus', 'Psehatovirus', 'Fionnbharthvirus',
                  'Papanivirus', 'Saphexavirus', 'Cbastvirus', 'Phobpsivirus', 'Quwivirus', 'Kuleanavirus',
                  'Avihepevirus', 'Plectrovirus', 'Delislevirus', 'Jujuvirus', 'Tuodvirus', 'Pipunevirus', 'Torbevirus',
                  'Gilsonvirus', 'Anativirus', 'Asfivirus', 'Enquatrovirus', 'Lomovskayavirus', 'Pygoscepivirus',
                  'Macariavirus', 'Ostreavirus', 'Akiravirus', 'Brizovirus', 'Grutrevirus', 'Tijeunavirus',
                  'Avibirnavirus', 'Parabovirus', 'Rivsvirus', 'Ericdabvirus', 'Betacarmovirus', 'Taipeivirus',
                  'Nehohpavirus', 'Epsilonarterivirus', 'Gammascleroulivirus', 'Yuyuevirus', 'Shihovirus',
                  'Limestonevirus', 'Comovirus', 'Depandovirus', 'Ixovirus', 'Jasminevirus', 'Cavemovirus',
                  'Lindendrivevirus', 'Twortvirus', 'Tefnutvirus', 'Narmovirus', 'Baikalvirus', 'Douglaswolinvirus',
                  'Xenophyvirus', 'Alphanucleorhabdovirus', 'Pujohnavirus', 'Rafivirus', 'Maculvirus', 'Aqualcavirus',
                  'Seussvirus', 'Bartonegtaviriform', 'Raunefjordenvirus', 'Gammainfluenzavirus', 'Jarilovirus',
                  'Persistencevirus', 'Faithunavirus', 'Sfunavirus', 'Oxychlovirus', 'Jacevirus', 'Mastrevirus',
                  'Lowelvirus', 'Deltacoronavirus', 'Oengusvirus', 'Betaarterivirus', 'Paundivirus', 'Yonginvirus',
                  'Pinnievirus', 'Marsupivirus', 'Cuauhnahuacvirus', 'Cunavirus', 'Klementvirus', 'Eowynvirus',
                  'Betasatellite', 'Loughboroughvirus', 'Gammanucleorhabdovirus', 'Seodaemunguvirus', 'Cervidpoxvirus',
                  'Lughvirus', 'Xinspivirus', 'Mehraxmevirus', 'Zhangjivirus', 'Ulegvirus', 'Etatorquevirus',
                  'Acadevirus', 'Cepunavirus', 'Ipivevirus', 'Monamovirus', 'Tidunavirus', 'Formivirus', 'Gruhelivirus',
                  'Kimihcavirus', 'Thalassavirus', 'Pulverervirus', 'Olmsdivirus', 'Gemycircularvirus',
                  'Sciuripoxvirus', 'Gammapolyomavirus', 'Denvervirus', 'Acadianvirus', 'Agatevirus', 'Vicialiavirus',
                  'Chivirus', 'Basiliskvirus', 'Stormageddonvirus', 'Magiavirus', 'Orthonairovirus', 'Rymovirus',
                  'Nyfulvavirus', 'Alfamovirus', 'Libanvirus', 'Dihsdivirus', 'Cyclophivirus', 'Sarumanvirus',
                  'Sabourvirus', 'Pedosvirus', 'Captovirus', 'Hostuviroid', 'Arequatrovirus', 'Whodehavirus',
                  'Penicillimonavirus', 'Lambdavirus', 'Feravirus', 'Thottimvirus', 'Endlipuvirus', 'Stehnavirus',
                  'Shangavirus', 'Pelarspovirus', 'Brucesealvirus', 'Brussowvirus', 'Phietavirus', 'Varunavirus',
                  'Kagunavirus', 'Larmunavirus', 'Pekhitvirus', 'Nitunavirus', 'Parhipatevirus', 'Gutovirus',
                  'Minipunavirus', 'Nazgulvirus', 'Lirnavirus', 'Dunedinvirus', 'Acridvirus', 'Weheuvirus',
                  'Cuevavirus', 'Dianlovirus', 'Ficleduovirus', 'Pseudovirus', 'Luloavirus', 'Avipoxvirus',
                  'Peduovirus', 'Shenzhenivirus', 'Bopivirus', 'Xylavirus', 'Gemsvirus', 'Sculuvirus', 'Usarudivirus',
                  'Sicregavirus', 'Dinovernavirus', 'Vicosavirus', 'Vesivirus', 'Deltanudivirus', 'Sertoctavirus',
                  'Nochtlivirus', 'Bostovirus', 'Saetivirus', 'Zetapapillomavirus', 'Chlorovirus', 'Woodruffvirus',
                  'Delmidovirus', 'Gammatorquevirus', 'Henifovirus', 'Psoetuvirus', 'Deltatectivirus', 'Pettyvirus',
                  'Muscodensovirus', 'Kilunavirus', 'Tibrovirus', 'Paadamvirus', 'Vojvodinavirus', 'Tortellinivirus',
                  'Gordtnkvirus', 'Rockefellervirus', 'Babusatellite', 'Fadolivirus', 'Cheoctovirus', 'Sidiousvirus',
                  'Salivirus', 'Atraxavirus', 'Luckybarnesvirus', 'Stylovirus', 'Rhadinovirus', 'Chatterjeevirus',
                  'Sdenfavirus', 'Gequatrovirus', 'Tremovirus', 'Cbunavirus', 'Cronusvirus', 'Apdecimavirus',
                  'Bongovirus', 'Muvirus', 'Veterinaerplatzvirus', 'Nieuwekanaalvirus', 'Bundooravirus', 'Phitrevirus',
                  'Septovirus', 'Bertelyvirus', 'Ionavirus', 'Huleruivirus', 'Wuhanvirus', 'Jeonjuvirus',
                  'Peternellavirus', 'Dyokappapapillomavirus', 'Wyahnevirus', 'Cunarovirus', 'Deltaflexivirus',
                  'Keghovirus', 'Sectovirus', 'Risingsunvirus', 'Makaravirus', 'Charlievirus', 'Lessievirus',
                  'Salvovirus', 'Xoxocotlavirus', 'Clavavirus', 'Villovirus', 'Firunevirus', 'Chloriridovirus',
                  'Mintinovirus', 'Thiyevirus', 'Kappapapillomavirus', 'Prosimiispumavirus', 'Piscichuvirus',
                  'Denfovirus', 'Limaivirus', 'Etdyvivirus', 'Lymphocryptovirus', 'Septimatrevirus', 'Karezivirus',
                  'Yellowseavirus', 'Jonvirus', 'Waewaevirus', 'Cohrdavirus', 'Hautrevirus', 'Kisquinquevirus',
                  'Eagleeyevirus', 'Anchaingvirus', 'Zeavirus', 'Cenphatecvirus', 'Toutatisvirus', 'Livupivirus',
                  'Bixzunavirus', 'Uetakevirus', 'Kroosvirus', 'Wahdswovirus', 'Sequivirus', 'Troedvirus', 'Gegavirus',
                  'Pippivirus', 'Alphaspiravirus', 'Ashucavirus', 'Priunavirus', 'Orthobunyavirus', 'Itarudivirus',
                  'Brambyvirus', 'Torradovirus', 'Madalivirus', 'Lostrhavirus', 'Klumppvirus', 'Tequintavirus',
                  'Parapoxvirus', 'Retbasiphovirus', 'Betabaculovirus', 'Tehdravirus', 'Siphunculivirus',
                  'Giardiavirus', 'Enterogokushovirus', 'Hordeivirus', 'Camtrevirus', 'Poncivirus',
                  'Auricularimonavirus', 'Bevemovirus', 'Drosmacovirus', 'Acionnavirus', 'Ponsvirus', 'Jhansiroadvirus',
                  'Entomobirnavirus', 'Curtovirus', 'Sourvirus', 'Pharaohvirus', 'Scophrhavirus', 'Changchunvirus',
                  'Ideskevirus', 'Tertilicivirus', 'Jiaoyazivirus', 'Mycoflexivirus', 'Huohcivirus', 'Hymovirus',
                  'Diatodnavirus', 'Whopevirus', 'Coatlandelriovirus', 'Gibbetvirus', 'Tiamatvirus', 'Totivirus',
                  'Seejivirus', 'Dismasvirus', 'Ikedavirus', 'Shihwivirus', 'Chirohepevirus', 'Yekorevirus',
                  'Patimovirus', 'Catalunyavirus', 'Betascleroulivirus', 'Glossinavirus', 'Dubuvirus', 'Vimunumvirus',
                  'Artiparvovirus', 'Badnavirus', 'Lullwatervirus', 'Kolpuevirus', 'Caligrhavirus', 'Libingvirus',
                  'Howevirus', 'Betabotoulivirus', 'Gehnevirus', 'Lauvirus', 'Negarvirus', 'Turbidovirus',
                  'Japarudivirus', 'Neptunevirus', 'Clownvirus', 'Jouyvirus', 'Spbetavirus', 'Dyoupsilonpapillomavirus',
                  'Gwanakrovirus', 'Chertseyvirus', 'Angristvirus', 'Minunavirus', 'Cehakivirus', 'Soetuvirus',
                  'Hapavirus', 'Lilmcdreamyvirus', 'Ruflodivirus', 'Sherbrookevirus', 'Orivirus', 'Shihmovirus',
                  'Odonatavirus', 'Topocuvirus', 'Zetahypovirus', 'Chrysonvirus', 'Wulfhauvirus', 'Trichomonasvirus',
                  'Orthoebolavirus', 'Wohudhevirus', 'Puahadnavirus', 'Toursvirus', 'Harrisonburgvirus', 'Tehmuvirus',
                  'Sedonavirus', 'Yulgyerivirus', 'Cedarrivervirus', 'Mastadenovirus', 'Acajnonavirus', 'Kecijavirus',
                  'Agnathovirus', 'Botrytimonavirus', 'Coleviroid', 'Nesevirus', 'Eregrovirus', 'Melvirus',
                  'Amubhivirus', 'Sicinivirus', 'Alphaentomopoxvirus', 'Dyotaupapillomavirus', 'Pelmivirus',
                  'Vieuvirus', 'Orthotospovirus', 'Victorivirus', 'Treiszetapapillomavirus', 'Phifelvirus',
                  'Ahduovirus', 'Jiforsuvirus', 'Treisthetapapillomavirus', 'Dpdavirus', 'Ourmiavirus', 'Trucevirus',
                  'Meblowovirus', 'Neritesvirus', 'Galvornvirus', 'Vequintavirus', 'Sixamavirus', 'Orthohantavirus',
                  'Betatorquevirus', 'Thiuhmevirus', 'Alphadrosrhavirus', 'Tohkunevirus', 'Ahtivirus', 'Obolenskvirus',
                  'Qeihnovirus', 'Unyawovirus', 'Thidevirus', 'Picardvirus', 'Gammapleolipovirus', 'Macavirus',
                  'Hunnivirus', 'Slepowronvirus', 'Lentavirus', 'Jalkavirus', 'Mulcrilevirus', 'Silviavirus',
                  'Jimmervirus', 'Rollinsvirus', 'Newforgelanevirus', 'Efbeekayvirus', 'Omohevirus', 'Alehxovirus',
                  'Bocovirus', 'Felispumavirus', 'Vhmlvirus', 'Betafusellovirus', 'Vashvirus', 'Huchismacovirus',
                  'Alphainfluenzavirus', 'Citricivirus', 'Moturavirus', 'Biquartavirus', 'Demapteravirus',
                  'Kelleziovirus', 'Grusopivirus', 'Anamdongvirus', 'Syrbvirus', 'Draflysatellite', 'Alphaovalivirus',
                  'Flaumdravirus', 'Pletoitzamnavirus', 'Manovirus', 'Kyungwonvirus', 'Condavirus', 'Limelightvirus',
                  'Alphanecrovirus', 'Gofduovirus', 'Protoparvovirus', 'Sclerotimonavirus', 'Patagivirus', 'Puirovirus',
                  'Phaeovirus', 'Theiavirus', 'Mavirus', 'Cehntrovirus', 'Typhavirus', 'Xiamenvirus',
                  'Siminovitchvirus', 'Epsilonpapillomavirus', 'Penoulivirus', 'Carbovirus', 'Ilarvirus',
                  'Secretariatvirus', 'Buhlduvirus', 'Faustvirus', 'Nerrivikvirus', 'Gihfavirus', 'Siadenovirus',
                  'Patiencevirus', 'Badaztecvirus', 'Sanstrivirus', 'Fischettivirus', 'Tanisvirus', 'Flowerpowervirus',
                  'Mahqeavirus', 'Konmavirus', 'Yushanvirus', 'Muarterivirus', 'Axeltriavirus', 'Vingilotevirus',
                  'Oleavirus', 'Semodevirus', 'Cyclovirus', 'Scapunavirus', 'Cahtavirus', 'Bjornvirus',
                  'Herpetohepadnavirus', 'Rhotorquevirus', 'Bovispumavirus', 'Pestivirus', 'Chaedoavirus', 'Minorvirus',
                  'Chopinvirus', 'Dyoepsilonpapillomavirus', 'Bacelvirus', 'Ceceduovirus', 'Shirahamavirus',
                  'Milvetsatellite', 'Chaphamaparvovirus', 'Lahcomavirus', 'Polemovirus', 'Mimasvirus',
                  'Gammatectivirus', 'Eceepunavirus', 'Loanvirus', 'Pospiviroid', 'Prunevirus', 'Xitorquevirus',
                  'Pepusduvirus', 'Yenihzavirus', 'Bendigovirus', 'Korravirus', 'Tocinivirus', 'Hatrivirus',
                  'Clecrusatellite', 'Tinalinvirus', 'Elerivirus', 'Faunusvirus', 'Aryavirus', 'Ermolevavirus',
                  'Whilavirus', 'Pemapivirus', 'Achlievirus', 'Wumpquatrovirus', 'Alphacarmotetravirus', 'Anphevirus',
                  'Anayavirus', 'Hiroshimavirus', 'Ashivirus', 'Backyardiganvirus', 'Aoqinvirus', 'Iggyvirus',
                  'Pahspavirus', 'Bowservirus', 'Buchananvirus', 'Carpasinavirus', 'Kylevirus', 'Tethysvirus',
                  'Canoevirus', 'Eneladusvirus', 'Tettorquevirus', 'Moloevirus', 'Pylasvirus', 'Gosmusatellite',
                  'Kahshuvirus', 'Lavrentievavirus', 'Nankokuvirus', 'Moonbeamvirus', 'Gammahypovirus', 'Magoulivirus',
                  'Pregotovirus', 'Agricanvirus', 'Oliverunavirus', 'Psouhdivirus', 'Chenonavirus', 'Morbillivirus',
                  'Heliosvirus', 'Mischivirus', 'Kirikabuvirus', 'Orinovirus', 'Freyavirus', 'Kantovirus',
                  'Weaselvirus', 'Betaricinrhavirus', 'Trigintaduovirus', 'Pohlevirus', 'Rabovirus', 'Salvavirus',
                  'Behunavirus', 'Silentrexvirus', 'Kablunavirus', 'Ascovirus', 'Bracoviriform', 'Mooreparkvirus',
                  'Meihzavirus', 'Hattifnattvirus', 'Aphroditevirus', 'Jelitavirus', 'Nahsuvirus', 'Kihsiravirus',
                  'Antennavirus', 'Diciambidensovirus', 'Allexivirus', 'Quadrivirus', 'Baltimorevirus', 'Britbratvirus',
                  'Poushouvirus', 'Samwavirus', 'Lillamyvirus', 'Tetraparvovirus', 'Cetarhavirus', 'Phulivirus',
                  'Phistoryvirus', 'Methovirus', 'Nonagvirus', 'Oceshuvirus', 'Luthavirus', 'Nyavirus', 'Morsusvirus',
                  'Lahndsivirus', 'Manuelvirus', 'Hepanhamaparvovirus', 'Carjivirus', 'Dahmuivirus', 'Ayakvirus',
                  'Jeilongvirus', 'Stopavirus', 'Sendosyvirus', 'Likavirus', 'Dubowvirus', 'Baxterfoxvirus',
                  'Mudcatvirus', 'Nekkelsvirus', 'Titanvirus', 'Rocahepevirus', 'Cystovirus', 'Vibakivirus',
                  'Kaypoctavirus', 'Gilesvirus', 'Macanavirus', 'Diegovirus', 'Podivirus', 'Deltapapillomavirus',
                  'Hehrovirus', 'Snuwdevirus', 'Omikronpapillomavirus', 'Sanyabayvirus', 'Marskhivirus', 'Harrekavirus',
                  'Iruqauvirus', 'Deltapartitivirus', 'Botoulivirus', 'Tinytimothyvirus', 'Wadgaonvirus',
                  'Amdoparvovirus', 'Coltivirus', 'Elpedvirus', 'Gammaretrovirus', 'Grondvirus', 'Aresaunavirus',
                  'Maldovirus', 'Dyoetapapillomavirus', 'Webervirus', 'Chiangmaivirus', 'Marthavirus', 'Pecentumvirus',
                  'Caroctavirus', 'Plymouthvirus', 'Prymnesiovirus', 'Klosterneuburgvirus', 'Petsuvirus',
                  'Kaohsiungvirus', 'Alefpapillomavirus', 'Opdykovirus', 'Purkyvirus', 'Gemytondvirus', 'Orbivirus',
                  'Yeziwivirus', 'Enterovirus', 'Wifcevirus', 'Orthoreovirus', 'Bolenivirus', 'Yohcadevirus',
                  'Cequinquevirus', 'Busanvirus', 'Kecuhnavirus', 'Magadivirus', 'Serangoonvirus', 'Steinhofvirus',
                  'Belbovirus', 'Minhovirus', 'Cellubavirus', 'Mazarbulvirus', 'Suseptimavirus', 'Dohlivirus',
                  'Epaquintavirus', 'Thetaarterivirus', 'Hemphillvirus', 'Beshanovirus', 'Bifseptvirus',
                  'Orthophasmavirus', 'Pararubulavirus', 'Mathaucavirus', 'Luchadorvirus', 'Thyrsuvirus',
                  'Tetuambidensovirus', 'Alphapleolipovirus', 'Campanilevirus', 'Scleroulivirus', 'Cytorhabdovirus',
                  'Cinqassovirus', 'Benyvirus', 'Tapjovirus', 'Grablovirus', 'Dalianvirus', 'Salmovirus',
                  'Getseptimavirus', 'Lihvevirus', 'Pamirivirus', 'Afonbuvirus', 'Abouovirus', 'Presleyvirus',
                  'Seamegvirus', 'Bacillarnavirus', 'Lacusarxvirus', 'Andurilvirus', 'Jupbevirus', 'Aphthovirus',
                  'Peeveelvirus', 'Cahtebovirus', 'Caloevirus', 'Stupavirus', 'Maaswegvirus', 'Abaiavirus',
                  'Terapinvirus', 'Duamitovirus', 'Tybeckvirus', 'Pacinivirus', 'Redjacvirus', 'Konkivirus',
                  'Vohsuavirus', 'Betatectivirus', 'Nihucivirus', 'Duonihilunusvirus', 'Sednavirus', 'Acanvirus',
                  'Genus', 'Bronvirus', 'Rivapovirus', 'Timirovirus', 'Mushuvirus', 'Psiaduvirus', 'Crifsvirus',
                  'Christensenvirus', 'Mexirudivirus', 'Avenavirus', 'Foetvirus', 'Inpeasmacovirus', 'Blosnavirus',
                  'Gegevirus', 'Vendettavirus', 'Sextaecvirus', 'Caulimovirus', 'Polymycovirus', 'Leonardvirus',
                  'Enfavirus', 'Lenusvirus', 'Primolicivirus', 'Orthopneumovirus', 'Fibrovirus', 'Canhaevirus',
                  'Ictavirus', 'Behevivirus', 'Arawsmovirus', 'Vipunavirus', 'Ormenosvirus', 'Cimpunavirus',
                  'Vendavirus', 'Besingivirus', 'Pushchinovirus', 'Ishugivirus', 'Percavirus', 'Nimphelosvirus',
                  'Gmuhndevirus', 'Cocosatellite', 'Phytoreovirus', 'Alphapolyomavirus', 'Delusorvirus', 'Fraservirus',
                  'Alphaletovirus', 'Hinehbovirus', 'Azorudivirus', 'Mollymurvirus', 'Kenoshavirus', 'Hzauvirus',
                  'Copernicusvirus', 'Liefievirus', 'Inbricusvirus', 'Stopalavirus', 'Maltschvirus', 'Lygehevirus',
                  'Adaiavirus', 'Kukulkanvirus', 'Pbunavirus', 'Wbetavirus', 'Kuravirus', 'Lehptevirus',
                  'Gallantivirus', 'Coeurvirus', 'Muscarsatellite', 'Blinduvirus', 'Andrewvirus', 'Mycoabscvirus',
                  'Ronavirus', 'Shuravirus', 'Pontusvirus', 'Sigmavirus', 'Mardecavirus', 'Thogotovirus', 'Marfavirus',
                  'Deltaretrovirus', 'Somasatellite', 'Bahscuvirus', 'Tsecebavirus', 'Sieqvirus', 'Sincthavirus',
                  'Triamitovirus', 'Betanucleorhabdovirus', 'Intasivirus', 'Bicehmovirus', 'Uliginvirus',
                  'Quaranjavirus', 'Brigitvirus', 'Ipomovirus', 'Serwervirus', 'Megrivirus', 'Lazuovirus',
                  'Tresduoquattuorvirus', 'Gammanudivirus', 'Citrovirus', 'Cripavirus', 'Mobuvirus', 'Vipetofemvirus',
                  'Lwoffvirus', 'Woesvirus', 'Orthobornavirus', 'Pleeduovirus', 'Nilusvirus', 'Kumottavirus',
                  'Riverridervirus', 'Ringilvirus', 'Opunvirus', 'Bisdanovirus', 'Bertavirus', 'Bcepfunavirus',
                  'Dinavirus', 'Etahypovirus', 'Errantivirus', 'Pogseptimavirus', 'Gualtarvirus', 'Aparavirus',
                  'Dicipivirus', 'Betaretrovirus', 'Sozzivirus', 'Nehujevirus', 'Ticahravirus', 'Palsdevirus',
                  'Gediminasvirus', 'Kanagawavirus', 'Dyopsipapillomavirus', 'Bdellomicrovirus', 'Plotvirus',
                  'Littlefixvirus', 'Closterovirus', 'Testadenovirus', 'Stoningtonvirus', 'Lonzbavirus',
                  'Philippevirus', 'Lacnuvirus', 'Namazuvirus', 'Alphatectivirus', 'Lingvirus', 'Chihyovirus',
                  'Siovirus', 'Drunivirus', 'Alphacrustrhavirus', 'Malagasivirus', 'Warsawvirus', 'Krischvirus',
                  'Horusvirus', 'Catfishvirus', 'Pecluvirus', 'Capripoxvirus', 'Piorkowskivirus', 'Stralarivirus',
                  'Leucotheavirus', 'Paulavirus', 'Gredihovirus', 'Yautsimvirus', 'Avunavirus', 'Koutsourovirus',
                  'Forzavirus', 'Wongtaivirus', 'Sogarnavirus', 'Vinehtivirus', 'Ageyesisatellite', 'Jilinvirus',
                  'Doupovirus', 'Hollowayvirus', 'Leefvirus', 'Hohltdevirus', 'Mechlorovirus', 'Andihavirus',
                  'Livvievirus', 'Gordonvirus', 'Samsavirus', 'Mylasvirus', 'Noahvirus', 'Rockvillevirus',
                  'Lilbeanievirus', 'Veracruzvirus', 'Dobrovirus', 'Kenyattavirus', 'Myoalterovirus', 'Aurivirus',
                  'Shuimuvirus', 'Shizishanvirus', 'Boloprevirus', 'Xuanwuvirus', 'Rehudzovirus', 'Becurtovirus',
                  'Behlfluvirus', 'Tangaroavirus', 'Antsirabevirus', 'Limnipivirus', 'Orthoavulavirus',
                  'Schnabeltiervirus', 'Betaendornavirus', 'Heilongjiangvirus', 'Pirifovirus', 'Haetaevirus',
                  'Whackvirus', 'Rhizomonavirus', 'Oscivirus', 'Reyvirus', 'Garovuvirus', 'Aptresvirus', 'Pipoluvirus',
                  'Thonkovirus', 'Heverleevirus', 'Avihepatovirus', 'Pahexavirus', 'Ningirsuvirus', 'Lagovirus',
                  'Bragavirus', 'Hetorquevirus', 'Alphafusellovirus', 'Nodensvirus', 'Rajidapivirus', 'Rhohmbavirus',
                  'Cukevirus', 'Sandinevirus', 'Arctuvirus', 'Novosibvirus', 'Citlodavirus', 'Kenamavirus',
                  'Cohcovirus', 'Gyeongsanvirus', 'Alexandravirus', 'Chidieberevirus', 'Decurrovirus', 'Radbaivirus',
                  'Dilzevirus', 'Pebcunavirus', 'Sirevirus', 'Wotdevirus', 'Siophivirus', 'Psimunavirus',
                  'Shamshuipovirus', 'Metsavirus', 'Brudgevirus', 'Ilzatvirus', 'Biseptimavirus', 'Alphapapillomavirus',
                  'Treisiotapapillomavirus', 'Dibbivirus', 'Zuysuivirus', 'Hagavirus', 'Percyvirus', 'Sentinelvirus',
                  'Bigmanorsvirus', 'Marseillevirus', 'Ampivirus', 'Arurhavirus', 'Wahbolevirus', 'Dohnjavirus',
                  'Tinebovirus', 'Controvirus', 'Mammarenavirus', 'Sleepyheadvirus', 'Aldhiuvirus', 'Lietduovirus',
                  'Tritonvirus', 'Isoldevirus', 'Baltivirus', 'Emperorvirus', 'Mekintivirus', 'Sheenvirus',
                  'Thriprhavirus', 'Anaposvirus', 'Indlulamithivirus', 'Pemunavirus', 'Ailurivirus', 'Daazvirus',
                  'Zitchvirus', 'Coopervirus', 'Gladiatorvirus', 'Siftrevirus', 'Papyrusvirus', 'Edenvirus',
                  'Lehptavirus', 'Ineyimevirus', 'Kembevirus', 'Alphapartitivirus', 'Betapapillomavirus', 'Appavirus',
                  'Sidiruavirus', 'Sperdavirus', 'Brunovirus', 'Eldridgevirus', 'Coprasatellite', 'Pahdacivirus',
                  'Angainorvirus', 'Paopuvirus', 'Deurplevirus', 'Alphasphaerolipovirus', 'Sawaravirus', 'Vaccinivirus',
                  'Betarhizoulivirus', 'Dichorhavirus', 'Jacunavirus', 'Varicellovirus', 'Annadreamyvirus',
                  'Saikungvirus', 'Metahepadnavirus', 'Dehgumevirus', 'Sanovirus', 'Unuamitovirus', 'Deltasatellite',
                  'Hnatkovirus', 'Simismacovirus', 'Celiavirus', 'Alphadintovirus', 'Taupapillomavirus', 'Clitovirus',
                  'Kirovvirus', 'Kehishuvirus', 'Dyochipapillomavirus', 'Epsilonpolyomavirus', 'Ichnoviriform',
                  'Bielevirus', 'Cynoglossusvirus', 'Crohivirus', 'Sandeparvovirus', 'Herugrimvirus', 'Eganvirus',
                  'Namakavirus', 'Gesputvirus', 'Seadornavirus', 'Miltonvirus', 'Natevirus', 'Beograduvirus',
                  'Agtrevirus', 'Aqualaruvirus', 'Huanghaivirus', 'Uukuvirus', 'Kuttervirus', 'Eapunavirus',
                  'Molluscipoxvirus', 'Thetapolyomavirus', 'Gammapartitivirus', 'Grisebachstrassevirus', 'Helacdivirus',
                  'Kerishovirus', 'Lambdaarterivirus', 'Okubovirus', 'Junavirus', 'Hemivirus', 'Locarnavirus',
                  'Alphahymrhavirus', 'Tunggulvirus', 'Burzaovirus', 'Camvirus', 'Vegasvirus', 'Sigmatorquevirus',
                  'Kochikohdavirus', 'Bromdenvirus', 'Wenrivirus', 'Fipivirus', 'Torchivirus', 'Salutenavirus',
                  'Risjevirus', 'Rainacovirus', 'Hihdivirus', 'Stehlmavirus', 'Nigecruvirus', 'Demiitzamnavirus',
                  'Wildcatvirus', 'Questintvirus', 'Scyllavirus', 'Jiangsuvirus', 'Meadowvirus', 'Noehsivirus',
                  'Paguronivirus', 'Tapwovirus', 'Niankuvirus', 'Andromedavirus', 'Umbravirus', 'Phlebovirus',
                  'Deltascleroulivirus', 'Vividuovirus', 'Enamovirus', 'Valbvirus', 'Raleighvirus', 'Archimedesvirus',
                  'Orthonoravirus', 'Deltapolyomavirus', 'Bellamyvirus', 'Mahdsavirus', 'Onyinyevirus', 'Dhillonvirus',
                  'Pegunavirus', 'Cantarevirus', 'Tantvirus', 'Teubervirus', 'Cytomegalovirus', 'Vapseptimavirus',
                  'Capistrivirus', 'Entovirus', 'Isavirus', 'Hehspivirus', 'Semotivirus', 'Sagamiharavirus',
                  'Lincruvirus', 'Arepavirus', 'Lokivirus', 'Barbavirus', 'Daredevilvirus', 'Mersinvirus',
                  'Cihsnivirus', 'Emaravirus', 'Mydovirus', 'Kafunavirus', 'Neferthenavirus', 'Powerballvirus',
                  'Fletchervirus', 'Ravavirus', 'Huhbevirus', 'Eastlansingvirus', 'Nouzillyvirus', 'Sasquatchvirus',
                  'Kunmingvirus', 'Buchavirus', 'Iridovirus', 'Unahavirus', 'Espurtavirus', 'Plaisancevirus',
                  'Dragsmacovirus', 'Lyndovirus', 'Widsokivirus', 'Bifilivirus', 'Rehihmevirus', 'Sokavirus',
                  'Psipapillomavirus', 'Menderavirus', 'Gimaduovirus', 'Thaumasvirus', 'Pteropopoxvirus',
                  'Henuseptimavirus', 'Kempsvovirus', 'Inovirus', 'Betadintovirus', 'Norovirus', 'Aviadenovirus',
                  'Lambdatorquevirus', 'Mutorquevirus', 'Wamavirus', 'Finnlakevirus', 'Midgardsormrvirus',
                  'Zhoulongquanvirus', 'Seuratvirus', 'Caeruleovirus', 'Ureyisuvirus', 'Keisodnavirus', 'Ivolevirus',
                  'Bucovirus', 'Orthoflavivirus', 'Tlsvirus', 'Cornievirus', 'Tenuivirus', 'Craquatrovirus',
                  'Pohlydovirus', 'Beejeyvirus', 'Stompvirus', 'Maenadvirus', 'Mivedwarsatellite', 'Immutovirus',
                  'Cebevirus', 'Shandongvirus', 'Salasvirus', 'Subclovsatellite', 'Fajavirus', 'Mareflavirus',
                  'Zhonglingvirus', 'Deltainfluenzavirus', 'Pitorquevirus', 'Bottigliavirus', 'Salovirus',
                  'Alphacoronavirus', 'Cornellvirus', 'Upsilontorquevirus', 'Kahucivirus', 'Onohmuvirus', 'Nereusvirus',
                  'Dechshavirus', 'Thurisazvirus', 'Laulavirus', 'Nuarterivirus', 'Sciuriunavirus', 'Xipapillomavirus',
                  'Vespertiliovirus', 'Eragrovirus', 'Ichtadenovirus', 'Betayadokarivirus', 'Mcgonagallvirus',
                  'Andhevirus', 'Apukhovirus', 'Sputnikvirus', 'Maculavirus', 'Callevirus', 'Micavirus',
                  'Gammacarmovirus', 'Gaiavirus', 'Birpovirus', 'Yvonnevirus', 'Alphamononivirus', 'Elmenteitavirus',
                  'Goukovirus', 'Mollyvirus', 'Solendovirus', 'Holosalinivirus', 'Wumptrevirus', 'Mupivirus',
                  'Anicalvirus', 'Fabenesatellite', 'Ferozepurvirus', 'Gonggongvirus', 'Demosthenesvirus',
                  'Delepquintavirus', 'Cicadellivirus', 'Dexdertvirus', 'Teschovirus', 'Wecineivirus',
                  'Gammafusarivirus', 'Vitivirus', 'Alphapironavirus', 'Panicovirus', 'Johnovirus', 'Kemicevirus',
                  'Mardivirus', 'Hohglivirus', 'Jiesduavirus', 'Paslahepevirus', 'Junduvirus', 'Wilsonroadvirus',
                  'Scoliodonvirus', 'Yumkaaxvirus', 'Gemykolovirus', 'Aalivirus', 'Icumivirus', 'Megabirnavirus',
                  'Parlovirus', 'Felismacovirus', 'Kalppathivirus', 'Sigmapapillomavirus', 'Duodecimduovirus',
                  'Labanvirus', 'Adahmuvirus', 'Garnievirus', 'Playavirus', 'Alternavirus', 'Sopolycivirus',
                  'Gregsiragusavirus', 'Gemyvongvirus', 'Luckytenvirus', 'Janusvirus', 'Justusliebigvirus',
                  'Blohavirus', 'Cyvirus', 'Sasdunavirus', 'Agmunavirus', 'Arawnvirus', 'Charybdisvirus', 'Hemipvirus',
                  'Wawtorquevirus', 'Pseudotevenvirus', 'Spizizenvirus', 'Dyoxipapillomavirus', 'Lanavirus',
                  'Almendravirus', 'Pamexvirus', 'Glyciruvirus', 'Stubburvirus', 'Sanguivirus', 'Gemykroznavirus',
                  'Chorovirus', 'Carnodivirus', 'Alphaabyssovirus', 'Gyrovirus', 'Stupnyavirus', 'Citrivirus',
                  'Karimacvirus', 'Alphaturrivirus', 'Psitorquevirus', 'Voulevirus', 'Traversvirus', 'Pehohrivirus',
                  'Seongbukvirus', 'Aminayvirus', 'Kajamvirus', 'Inhavirus', 'Creshivirus', 'Zukovirus',
                  'Salchichonvirus', 'Dongdastvirus', 'Akonivirus', 'Alphatrevirus', 'Sdribtuvirus', 'Menegrothvirus',
                  'Dyophipapillomavirus', 'Timquatrovirus', 'Samunavirus', 'Chalconvirus', 'Sustrivirus', 'Tedavirus',
                  'Rochuvirus', 'Lulohlevirus', 'Salacisavirus', 'Betanemrhavirus', 'Kayfunavirus', 'Phelinovirus',
                  'Avsunviroid', 'Longwoodvirus', 'Hemiambidensovirus', 'Muminvirus', 'Tsukubavirus', 'Emcearvirus',
                  'Byrnievirus', 'Sehpovirus', 'Aguilavirus', 'Wulosvivirus', 'Hacihdavirus', 'Kryptosalinivirus',
                  'Mahshuvirus', 'Leporipoxvirus', 'Pollyceevirus', 'Bafinivirus', 'Tieomvirus', 'Nezavisimistyvirus',
                  'Benedictvirus', 'Amalgavirus', 'Yongunavirus', 'Ociwvivirus', 'Orthopoxvirus', 'Oshimavirus',
                  'Hylipavirus', 'Henipavirus', 'Oneupvirus', 'Franklinbayvirus', 'Adahivirus', 'Waedenswilvirus',
                  'Triniovirus', 'Pormufvirus', 'Alphatorquevirus', 'Hadakavirus', 'Yatapoxvirus', 'Bocaparvovirus',
                  'Nematovirus', 'Casadabanvirus', 'Henunavirus', 'Cosmacovirus', 'Keshuvirus', 'Obscuruvirus',
                  'Chlamydiamicrovirus', 'Armstrongvirus', 'Alphamesonivirus', 'Hongcheonvirus', 'Rerduovirus',
                  'Reipivirus', 'Haifavirus', 'Salisharnavirus', 'Saguarovirus', 'Rhizidiovirus', 'Nepovirus',
                  'Torovirus', 'Xaviavirus', 'Vectrevirus', 'Phimunavirus', 'Kiwsmaevirus', 'Pepyhexavirus',
                  'Wumivirus', 'Yuhrihovirus', 'Vebetovirus', 'Aquareovirus', 'Klausavirus', 'Ashcevirus',
                  'Pefuambidensovirus', 'Kapieceevirus', 'Catindovirus', 'Lambavirus', 'Tomasvirus', 'Mincapvirus',
                  'Mimivirus', 'Neratovirus', 'Wanchaivirus', 'Amginevirus', 'Iapetusvirus', 'Glamdringvirus',
                  'Simpcentumvirus', 'Nymphadoravirus', 'Gambievirus', 'Dyolambdapapillomavirus', 'Idnoreovirus',
                  'Deltavirus', 'Saltrevirus', 'Luteovirus', 'Julieunavirus', 'Dyomupapillomavirus', 'Mitdiwavirus',
                  'Brachyspigtaviriform', 'Deseoctovirus', 'Mooglevirus', 'Myducvirus', 'Cardoreovirus', 'Kayvirus',
                  'Tikiyavirus', 'Alegriavirus', 'Kokobelvirus', 'Rhizoulivirus', 'Innmovirus', 'Lineavirus',
                  'Llyrvirus', 'Kelquatrovirus', 'Darnbovirus', 'Martavirus', 'Manhattanvirus', 'Dyorhopapillomavirus',
                  'Galenevirus', 'Tonitrusvirus', 'Mosavirus', 'Kisinvirus', 'Elunavirus', 'Symapivirus', 'Ushumevirus',
                  'Aveparvovirus', 'Huhmpluvirus', 'Piscesmortuivirus', 'Electravirus', 'Raphidovirus', 'Gemykrogvirus',
                  'Alphachrysovirus', 'Apeevirus', 'Sehcovirus', 'Deltabaculovirus', 'Naesvirus', 'Mahrahovirus',
                  'Scottvirus', 'Sasvirus', 'Supelovirus', 'Skunavirus', 'Coetzeevirus', 'Endehruvirus',
                  'Upsilonpapillomavirus', 'Peropuvirus', 'Imeberivirus', 'Broinstvirus', 'Jwalphavirus',
                  'Gammacoronavirus', 'Gillianvirus', 'Isoihlovirus', 'Shomudavirus', 'Hawkeyevirus', 'Feofaniavirus',
                  'Bahdevuvirus', 'Arsenicumvirus', 'Nohivirus', 'Narnavirus', 'Niuhvovirus', 'Scutavirus',
                  'Myrropivirus', 'Rosavirus', 'Pelamoviroid', 'Cybitervirus', 'Replylivirus', 'Lastavirus',
                  'Segzyvirus', 'Glazvirus', 'Sparkyvirus', 'Mintuvirus', 'Shanbavirus', 'Avihepadnavirus', 'Emesvirus',
                  'Capillovirus', 'Deltatorquevirus', 'Soymovirus', 'Leishmaniavirus', 'Fairfaxidumvirus',
                  'Philtcovirus', 'Thobivirus', 'Oceanusvirus', 'Bromovirus', 'Bidensovirus', 'Tyrahlevirus',
                  'Qadamvirus', 'Chounavirus', 'Moineauvirus', 'Muscavirus', 'Wilnyevirus', 'Porrectionivirus',
                  'Coccolithovirus', 'Phikmvvirus', 'Metavirus', 'Dioscovirus', 'Epsilonscleroulivirus', 'Nimanivirus',
                  'Vilniusvirus', 'Huangshavirus', 'Betatristromavirus', 'Trinavirus', 'Mapvirus', 'Icerudivirus',
                  'Pagohnivirus', 'Smoothievirus', 'Pediavirus', 'Crinivirus', 'Hohrdovirus', 'Radostvirus',
                  'Kostyavirus', 'Marafivirus', 'Dragolirvirus', 'Wahtavirus', 'Lazarusvirus', 'Siatvirus', 'Dagavirus',
                  'Beenievirus', 'Fagihovirus', 'Fudhoevirus', 'Emnonavirus', 'Turncurtovirus', 'Wishivirus',
                  'Aquamavirus', 'Pomeroyivirus', 'Xuquatrovirus', 'Metalloincertoparvovirus', 'Kakivirus',
                  'Bilifuvirus', 'Gaunavirus', 'Kyanivirus', 'Medusavirus', 'Iwahcevirus', 'Shandvirus',
                  'Kvaramitovirus', 'Unaquatrovirus', 'Akihdevirus', 'Bippervirus', 'Kahfsdivirus', 'Kehruavirus',
                  'Lyssavirus', 'Vasivirus', 'Actinovirus', 'Kujavirus', 'Attisvirus', 'Kleczkowskavirus',
                  'Dyosigmapapillomavirus', 'Reptillovirus', 'Aquabirnavirus', 'Quivirus', 'Botybirnavirus',
                  'Seawadnavirus', 'Elveevirus', 'Blafavirus', 'Senecavirus', 'Maxrubnervirus', 'Polerovirus',
                  'Homochaacvirus', 'Vellamovirus', 'Deltahypovirus', 'Carvajevirus', 'Triatovirus', 'Rusvolovirus',
                  'Hukuchivirus', 'Novemvirus', 'Dehcevirus', 'Deevirus', 'Mufasoctovirus', 'Borockvirus',
                  'Dybvigvirus', 'Bovismacovirus', 'Goravirus', 'Sunshinevirus', 'Bakolyvirus', 'Macronovirus',
                  'Yemegivirus', 'Unicornvirus', 'Hukohnovirus', 'Rigallicvirus', 'Claudivirus', 'Lumosvirus',
                  'Sargevirus', 'Nitmarvirus', 'Nehpavirus', 'Dyonupapillomavirus', 'Gimeltorquevirus',
                  'Jamesmcgillvirus', 'Betanudivirus', 'Thetapapillomavirus', 'Ephemerovirus', 'Bonaevitaevirus',
                  'Marienburgvirus', 'Nasenivirus', 'Cecivirus', 'Mimoreovirus', 'Oslovirus', 'Clampvirus',
                  'Capnelvirus', 'Tepovirus', 'Epsilontectivirus', 'Orthopicobirnavirus', 'Citexvirus', 'Brikhyavirus',
                  'Mazuvirus', 'Lightbulbvirus', 'Lilyvirus', 'Eiauvirus', 'Ruthyvirus', 'Macluravirus', 'Daletvirus',
                  'Caminolopintovirus', 'Limdunavirus', 'Myrnavirus', 'Pifdecavirus', 'Pawinskivirus', 'Finchvirus',
                  'Swihdzovirus', 'Eisenstarkvirus', 'Muyegivirus', 'Krakvirus', 'Betterkatzvirus', 'Wolominvirus',
                  'Novosibovirus', 'Miamivirus', 'Bavovirus', 'Gernuduvirus', 'Cimandefvirus', 'Ingelinevirus',
                  'Bridgettevirus', 'Qubevirus', 'Gammaentomopoxvirus', 'Rowavirus', 'Teciucevirus', 'Sortsnevirus',
                  'Hartmanivirus', 'Dolusvirus', 'Daemvirus', 'Herbevirus', 'Kanaloavirus', 'Seahorsevirus',
                  'Immanueltrevirus', 'Sapelovirus', 'Doliuvirus', 'Hedwigvirus', 'Burrovirus', 'Boscovirus',
                  'Nonanavirus', 'Apricotvirus', 'Insbruvirus', 'Quhwahvirus', 'Austintatiousvirus',
                  'Protoambidensovirus', 'Baileybluvirus', 'Lobdovirus', 'Oinezvirus', 'Jargovirus', 'Pacuvirus',
                  'Blattambidensovirus', 'Zedzedvirus', 'Erbovirus', 'Gohshovirus', 'Chimshavirus', 'Liebevirus',
                  'Galvastonvirus', 'Polybotosvirus', 'Skogvirus', 'Crustavirus', 'Betahypovirus', 'Foveavirus',
                  'Cryspovirus', 'Myosmarvirus', 'Eosonovirus', 'Ranavirus', 'Plazymidvirus', 'Watanabevirus',
                  'Zindervirus', 'Quesadillavirus', 'Penstylhamaparvovirus', 'Gruunavirus', 'Piedvirus', 'Kuhshuvirus',
                  'Pasivirus', 'Scarabeuvirus', 'Muldoonvirus', 'Yasminevirus', 'Betaguttavirus', 'Erskinevirus',
                  'Pegivirus', 'Maxdohrnvirus', 'Gaprivervirus', 'Kojivirus', 'Alpharicinrhavirus', 'Choctavirus',
                  'Fohxhuevirus', 'Mobatvirus', 'Nadsecevirus', 'Yingchengvirus', 'Betatetravirus', 'Ripduovirus',
                  'Panjvirus', 'Gammabaculovirus', 'Kairosalinivirus', 'Tabernariusvirus', 'Pariacacavirus',
                  'Versovirus', 'Tetipavirus', 'Treisepsilonpapillomavirus', 'Valovirus', 'Aleyavirus',
                  'Beecentumtrevirus', 'Chinihovirus', 'Perrunavirus', 'Efquatrovirus', 'Niginuvirus', 'Potyvirus',
                  'Yeshinuvirus', 'Asteriusvirus', 'Hexartovirus', 'Pektosvirus', 'Oryzavirus', 'Jedunavirus',
                  'Sukkupivirus', 'Miniambidensovirus', 'Sashavirus', 'Fukuivirus', 'Teetrevirus', 'Ronaldovirus',
                  'Sabavirus', 'Sawgrhavirus', 'Idaeovirus', 'Nylescharonvirus', 'Zetapolyomavirus', 'Tofonivirus',
                  'Pavtokvirus', 'Dagazvirus', 'Audreyjarvisvirus', 'Apscaviroid', 'Lirvirus', 'Schmidtvirus',
                  'Cahrlavirus', 'Dosmizivirus', 'Novirhabdovirus', 'Dhakavirus', 'Bosavirus', 'Gustavvirus',
                  'Nanhuvirus', 'Bossavirus', 'Bihdovirus', 'Anthonyvirus', 'Pipefishvirus', 'Lederbergvirus',
                  'Suturavirus', 'Fabavirus', 'Simiispumavirus', 'Popoffvirus', 'Anulavirus', 'Tahluvirus',
                  'Mukerjeevirus', 'Phabquatrovirus', 'Psecadovirus', 'Kehmevirus', 'Ghunavirus', 'Curiovirus',
                  'Rhodovulugtaviriform', 'Murciavirus', 'Votkovvirus', 'Blunervirus', 'Hupolycivirus', 'Kemiovirus',
                  'Huelvavirus', 'Manrohovirus', 'Vesehyavirus', 'Phikzvirus', 'Ravinvirus', 'Culicidavirus',
                  'Ceduovirus', 'Molucevirus', 'Banchanvirus', 'Latrobevirus', 'Rosadnavirus', 'Petruschkyvirus',
                  'Avastrovirus', 'Kisquattuordecimvirus', 'Sawastrivirus', 'Draselvirus', 'Bluvavirus',
                  'Kolesnikvirus', 'Igirivirus', 'Alphahypovirus', 'Tigunavirus', 'Minusuvirus', 'Charybdivirus',
                  'Boosepivirus', 'Jarrellvirus', 'Ayaqvirus', 'Godonkavirus', 'Efekovirus', 'Powvirus',
                  'Phrappuccinovirus', 'Jenstvirus', 'Gemygorvirus', 'Tilapinevirus', 'Orthotulasvirus', 'Bohnovirus',
                  'Tehnicivirus', 'Biavirus', 'Salinovirus', 'Culoivirus', 'Doucettevirus', 'Ichtchaphamaparvovirus',
                  'Pahsextavirus', 'Poecivirus', 'Fengtaivirus', 'Grendvuvirus', 'Gamtrevirus', 'Pteridovirus',
                  'Nupapillomavirus', 'Illuinvirus', 'Huylevirus', 'Milihnovirus', 'Kohmavirus', 'Vansinderenvirus',
                  'Hpunavirus', 'Arvduovirus', 'Bonzesmacovirus', 'Mucrahivirus', 'Cobrasixvirus', 'Omicrontorquevirus',
                  'Galaxyvirus', 'Schiekvirus', 'Schmidvirus', 'Bixiavirus', 'Nahantvirus', 'Arihsbuvirus',
                  'Tamanovirus', 'Nacovirus', 'Sophoyesatellite', 'Foxquatrovirus', 'Chosvirus', 'Cucumovirus',
                  'Aphenovirus', 'Kamchatkavirus', 'Skhembuvirus', 'Cahrpivirus', 'Pohtamavirus', 'Amplylivirus',
                  'Pacehavirus', 'Temfrudevirus', 'Plateaulakevirus', 'Alachuavirus', 'Rhodobactegtaviriform',
                  'Lambdapapillomavirus', 'Hicfunavirus', 'Yokohamavirus', 'Entnonagintavirus', 'Sclerodarnavirus',
                  'Orthocurvulavirus', 'Mohonavirus', 'Predatorvirus', 'Mustelpoxvirus', 'Pleetrevirus', 'Aorunvirus',
                  'Kumaovirus', 'Makelovirus', 'Colunavirus', 'Pterovirus', 'Reginaelenavirus', 'Epseptimavirus',
                  'Sapovirus', 'Phialvirus', 'Aranavirus', 'Kieseladnavirus', 'Myxoctovirus', 'Epsilonhypovirus',
                  'Mguuvirus', 'Bristolvirus', 'Chitorquevirus', 'Whispovirus', 'Plasmopamonavirus', 'Atlauavirus',
                  'Etapapillomavirus', 'Lymphocystivirus', 'Parahepadnavirus', 'Poindextervirus', 'Wanderervirus',
                  'Palaemonvirus', 'Mocruvirus', 'Bohxovirus', 'Phabiovirus', 'Pagavirus', 'Pradovirus', 'Myradeevirus',
                  'Saundersvirus', 'Marvinvirus', 'Nehumivirus', 'Horwuvirus', 'Pudlivirus', 'Peatvirus', 'Andhravirus',
                  'Veravirus', 'Ganiavirus', 'Rogunavirus', 'Hadassahvirus', 'Tehnexuvirus', 'Badaguanvirus',
                  'Tegunavirus', 'Fagihyuvirus', 'Oncotshavirus', 'Dependoparvovirus', 'Tamkungvirus', 'Cuauhtlivirus',
                  'Perhabdovirus', 'Getalongvirus', 'Aobingvirus', 'Plasmavirus', 'Dyopipapillomavirus',
                  'Kwaitsingvirus', 'Bignuzvirus', 'Carettavirus', 'Laimuvirus', 'Ludopivirus', 'Alphacarmovirus',
                  'Breudwovirus', 'Sessunavirus', 'Iotapapillomavirus', 'Tuskovirus', 'Metaavulavirus', 'Richievirus',
                  'Amoyvirus', 'Paclarkvirus', 'Osigowavirus', 'Lakivirus', 'Soupsvirus', 'Tulanevirus', 'Warwickvirus',
                  'Halcyonevirus', 'Oblavirus', 'Pokkenvirus', 'Mivirus', 'Rauchvirus', 'Batravirus', 'Skysandvirus',
                  'Dyoomikronpapillomavirus', 'Mosigvirus', 'Snuvirus', 'Refugevirus', 'Kahnovirus', 'Nanhaivirus',
                  'Dahmuvirus', 'Knuthellervirus', 'Aghbyvirus', 'Seoulvirus', 'Metrivirus', 'Yermavirus',
                  'Bcepmuvirus', 'Dyothetapapillomavirus', 'Qingdaovirus', 'Marnavirus', 'Pokrovskaiavirus',
                  'Decadevirus', 'Uwajimavirus', 'Manticavirus', 'Takahashivirus', 'Higashivirus', 'Corticovirus',
                  'Donellivirus', 'Capvunavirus', 'Mahraivirus', 'Loriparvovirus', 'Rodtovirus', 'Teseptimavirus',
                  'Simplexvirus', 'Omegavirus', 'Arnorvirus', 'Podtsbuvirus', 'Alphalipothrixvirus', 'Cuernavacavirus',
                  'Petuvirus', 'Thetisvirus', 'Rosariovirus', 'Centapoxvirus', 'Copasivirus', 'Vapochuvirus',
                  'Svunavirus', 'Tinduovirus', 'Betainfluenzavirus', 'Omegatorquevirus', 'Harkavirus', 'Rubivirus',
                  'Angelvirus', 'Begomovirus', 'Kafavirus', 'Aokuangvirus', 'Potexvirus', 'Striavirus',
                  'Lentimonavirus', 'Puduphavirus', 'Gahmegovirus', 'Helsingorvirus', 'Kochitakasuvirus', 'Lophivirus',
                  'Smudhfivirus', 'Kinglevirus', 'Glaucusvirus', 'Rosebushvirus', 'Dinodnavirus', 'Sweetvirus',
                  'Trungvirus', 'Kagamiyamavirus', 'Gehrmavirus', 'Veewebvirus', 'Senitvirus', 'Khurdivirus',
                  'Coriovirus', 'Obhoarovirus', 'Nicedsevirus', 'Platypuvirus', 'Dinornavirus', 'Manohtivirus',
                  'Aerosvirus', 'Rimavirus', 'Hubeivirus', 'Whiteheadvirus', 'Scloravirus', 'Piponevirus',
                  'Eclunavirus', 'Fiyodovirus', 'Porprismacovirus', 'Sinsheimervirus', 'Mieseafarmvirus',
                  'Przondovirus', 'Yahnavirus', 'Hoswirudivirus', 'Suwonvirus', 'Phobosvirus', 'Ghobesvirus',
                  'Drulisvirus', 'Jolieduovirus', 'Mahjnavirus', 'Coguvirus', 'Eilatmyovirus', 'Gelderlandvirus',
                  'Xooduovirus', 'Kozyakovvirus', 'Taranisvirus', 'Hudivirus', 'Deltalipothrixvirus',
                  'Quadragintavirus', 'Decapodiridovirus', 'Nutorquevirus', 'Luzseptimavirus', 'Rosenblumvirus',
                  'Santafevirus', 'Tohvovirus', 'Dalvirus', 'Anedhivirus', 'Tankvirus', 'Betapolyomavirus',
                  'Aleptorquevirus', 'Hoptevirus', 'Siaravirus', 'Vidquintavirus', 'Pipapillomavirus',
                  'Alphatristromavirus', 'Firingavirus', 'Nahrudavirus', 'Setohruvirus', 'Betapartitivirus',
                  'Whietlevirus', 'Chimpavirus', 'Virgulavirus', 'Lafunavirus', 'Becedseptimavirus', 'Hapunavirus',
                  'Swiduovirus', 'Wellingtonvirus', 'Merhavirus', 'Sertovirus', 'Shantouvirus', 'Empivirus',
                  'Avesvirus', 'Omarvirus', 'Napahaivirus', 'Machlomovirus', 'Oekfovirus', 'Yonseivirus',
                  'Pollockvirus', 'Foussvirus', 'Elvirus', 'Gorganvirus', 'Avocadovirus', 'Bievrevirus', 'Triduovirus',
                  'Pleakleyvirus', 'Kudohovirus', 'Telnavirus', 'Parechovirus', 'Chakrabartyvirus', 'Alisovirus',
                  'Socyvirus', 'Kayeltresvirus', 'Tymovirus', 'Cocadviroid', 'Machinavirus', 'Vhulanivirus',
                  'Seongnamvirus', 'Hubavirus', 'Galunavirus', 'Treisdeltapapillomavirus', 'Tredecimvirus',
                  'Yihwangvirus', 'Schizotequatrovirus', 'Tuwendivirus', 'Schubertvirus', 'Evevirus', 'Foxunavirus',
                  'Pagevirus', 'Rahariannevirus', 'Finvirus', 'Skrubnovirus', 'Salmonpoxvirus', 'Kappatorquevirus',
                  'Hopescreekvirus', 'Fipvunavirus', 'Kobbarisatellite', 'Eponavirus', 'Phayoncevirus', 'Dorisvirus',
                  'Imvubuvirus', 'Cronosvirus', 'Bonghivirus', 'Abbeymikolonvirus', 'Cultervirus', None, 'Kuhfotivirus',
                  'Furovirus', 'Lasallevirus', 'Berhavirus', 'Lubbockvirus', 'Madisduvirus', 'Cavevirus',
                  'Protobacilladnavirus', 'Barnyardvirus', 'Capulavirus', 'Scappvirus', 'Coruscantvirus', 'Zarhavirus',
                  'Thetahypovirus', 'Nampongvirus', 'Hudovirus', 'Gundelvirus', 'Potamoivirus', 'Nahjiuvirus',
                  'Sobemovirus', 'Axomammavirus', 'Hirvovirus', 'Gammaarterivirus', 'Jahgtovirus', 'Loudonvirus',
                  'Glaedevirus', 'Farahnazvirus', 'Sakobuvirus', 'Chipolycivirus', 'Spiromicrovirus', 'Yangvirus',
                  'Treisetapapillomavirus', 'Sharonstreetvirus', 'Aquaparamyxovirus', 'Lebriduvirus', 'Yeceytrevirus',
                  'Tupavirus', 'Bohwovirus', 'Alphabaculovirus', 'Fowlmouthvirus', 'Krampusvirus', 'Chordovirus',
                  'Sadwavirus', 'Virtovirus', 'Aquambidensovirus', 'Cheungvirus', 'Nyceiraevirus', 'Pankowvirus',
                  'Abidjanvirus', 'Ledantevirus', 'Yanchengvirus', 'Nipunavirus', 'Winklervirus', 'Buorbuivirus',
                  'Dyozetapapillomavirus', 'Clostunsatellite', 'Bequatrovirus', 'Moumouvirus', 'Respirovirus',
                  'Eracentumvirus', 'Brujitavirus', 'Gervaisevirus', 'Beceayunavirus', 'Berdovirus', 'Hiyaavirus',
                  'Velarivirus', 'Phapecoctavirus', 'Dugnivirus', 'Cintrevirus', 'Vipivirus', 'Aurunvirus',
                  'Epsilontorquevirus', 'Phipapillomavirus', 'Alpharetrovirus', 'Ohlsrhavirus', 'Loptevirus',
                  'Pidchovirus', 'Nebovirus', 'Betanodavirus', 'Infulavirus', 'Shaspivirus', 'Alphaarterivirus',
                  'Innesvirus', 'Chlurivirus', 'Caecilivirus', 'Crahelivirus', 'Mupapillomavirus', 'Ophiovirus',
                  'Harbinvirus', 'Thiwvovirus', 'Sphonivirus', 'Dronavirus', 'Wroclawvirus', 'Wollypogvirus',
                  'Iltovirus', 'Pakpunavirus', 'Colossusvirus', 'Aegirvirus', 'Skatevirus', 'Phulihavirus',
                  'Laminvirus', 'Alphanudivirus', 'Derbicusvirus', 'Gunawavirus', 'Elaviroid', 'Bandavirus',
                  'Cymopoleiavirus', 'Macdonaldcampvirus', 'Pikminvirus', 'Gammaflexivirus', 'Kimonavirus',
                  'Vernevirus', 'Lohmavirus', 'Anatolevirus', 'Alphavirus', 'Tsarbombavirus', 'Trinevirus',
                  'Damravirus', 'Otagovirus', 'Wphvirus', 'Firehammervirus', 'Drivevirus', 'Skarprettervirus',
                  'Andhaxevirus', 'Alcyoneusvirus', 'Suipoxvirus', 'Equispumavirus', 'Prasinovirus', 'Cypovirus',
                  'Fibralongavirus', 'Orthomarburgvirus', 'Phyllomonavirus', 'Aarhusvirus', 'Attoomivirus',
                  'Potamipivirus', 'Elemovirus', 'Minovirus', 'Kahraivirus', 'Kotilavirus', 'Trinifflemingvirus',
                  'Sexopuavirus', 'Moovirus', 'Ishigurovirus', 'Dianthovirus', 'Sdonativirus', 'Privateervirus',
                  'Pohlodivirus', 'Piscihepevirus', 'Thornevirus', 'Hubramonavirus', 'Iteradensovirus', 'Poacevirus',
                  'Tsamsavirus', 'Tungrovirus', 'Duhcivirus', 'Lolavirus', 'Tobravirus', 'Lambovirus',
                  'Deltaarterivirus', 'Fijivirus', 'Aranbvirus', 'Robigovirus', 'Tritimovirus', 'Zurivirus',
                  'Antichaacvirus', 'Triplejayvirus', 'Iodovirus', 'Suhnsivirus', 'Saldibavirus', 'Trichovirus',
                  'Betapaprhavirus', 'Enhodamvirus', 'Puppervirus', 'Irtavirus', 'Yosifvirus', 'Pehsaduvirus',
                  'Cahdavirus', 'Scuadavirus', 'Jiaodavirus', 'Babosmacovirus', 'Arpirivirus', 'Icepovirus',
                  'Kingevirus', 'Myriavirus', 'Aleybvirus', 'Bicaudavirus', 'Avanivirus', 'Galateavirus', 'Sholavirus',
                  'Wuhivirus', 'Exceevirus', 'Felipivirus', 'Astrithrvirus', 'Orthodiscovirus', 'Rotavirus',
                  'Leicestervirus', 'Murrayvirus', 'Barnavirus', 'Yushanluvirus', 'Shalavirus', 'Xipdecavirus',
                  'Greenvirus', 'Odiravirus', 'Punavirus', 'Dardanusvirus', 'Gahlovirus', 'Tibirnivirus',
                  'Mementomorivirus', 'Purivirus', 'Schmittlotzvirus', 'Topilevirus', 'Tepukevirus', 'Pihngevirus',
                  'Sripuvirus', 'Passerivirus', 'Fejonovirus', 'Gammapapillomavirus', 'Shenzhenvirus', 'Seunavirus',
                  'Xylivirus', 'Ferlavirus', 'Cacepaovirus', 'Lagaffevirus', 'Homburgvirus', 'Caelumvirus',
                  'Tobamovirus', 'Microwolfvirus', 'Chuhaivirus', 'Dehkhevirus', 'Ravarandavirus', 'Betahymrhavirus',
                  'Mamastrovirus', 'Ocetevirus', 'Mihkrovirus', 'Kihrivirus', 'Saintgironsvirus', 'Cyamitesvirus',
                  'Taceavirus', 'Mahlunavirus', 'Konstantinevirus', 'Dyoiotapapillomavirus', 'Cheravirus',
                  'Alphapermutotetravirus', 'Phasivirus', 'Aranruthvirus', 'Johnsonvirus', 'Guelphvirus', 'Shoyavirus',
                  'Tapikevirus', 'Hyjrovirus', 'Keylargovirus', 'Tsuhreavirus', 'Chobevirus', 'Kihryuvirus',
                  'Waikavirus', 'Synelinevirus', 'Okavirus', 'Vulnificusvirus', 'Alphaglobulovirus', 'Gahlinevirus',
                  'Alphayadokarivirus', 'Roskildevirus', 'Wizardvirus', 'Ashduovirus', 'Alphafusarivirus', 'Bidhavirus',
                  'Nevillevirus', 'Tawavirus', 'Surghavirus', 'Cinunavirus', 'Betacoronavirus', 'Wanjuvirus',
                  'Tottorivirus']

    # 使用正则表达式匹配ORGANISM部分
    organism_match = re.search(r'ORGANISM\s*<a href=".*</a>[\s]*([a-zA-Z;\s1-9]*).\sREFERENCE', html_content)
    if organism_match:
        organism = organism_match.group(1)
    else:
        return ""  # 如果未匹配到ORGANISM部分，返回空字符串

    # 使用正则表达式匹配英文单词部分
    words = re.findall(r'\b[A-Za-z]+\b', organism)

    # 初始化匹配单词语字符串

    # 遍历单词列表，检查是否与给定词列表中的词语匹配
    for word in words:
        if word in genus_list:
            return word
