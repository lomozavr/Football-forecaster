import os

# Абсолютный путь к файлу
CSV_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'teams_data.csv')

csv_data = """team,player_name,position,age,rating
Argentina,Emiliano Martinez,GK,31,7.8
Argentina,Nahuel Molina,DF,26,7.4
Argentina,Cristian Romero,DF,26,7.6
Argentina,Nicolas Otamendi,DF,36,7.3
Argentina,Marcos Acuna,DF,32,7.3
Argentina,Leandro Paredes,MF,30,7.4
Argentina,Giovani Lo Celso,MF,28,7.3
Argentina,Enzo Fernandez,MF,23,7.4
Argentina,Lionel Messi,FW,37,8.5
Argentina,Alejandro Garnacho,FW,20,7.5
Argentina,Julian Alvarez,FW,24,7.6
Argentina,Lautaro Martinez,FW,27,7.7
Argentina,Paulo Dybala,FW,30,7.7
Brazil,Alisson,GK,31,7.7
Brazil,Marquinhos,DF,30,7.5
Brazil,Gabriel Magalhaes,DF,26,7.4
Brazil,Danilo,DF,33,7.2
Brazil,Eder Militao,DF,26,7.5
Brazil,Bruno Guimaraes,MF,26,7.5
Brazil,Lucas Paqueta,MF,27,7.4
Brazil,Raphinha,FW,27,7.5
Brazil,Vinicius Junior,FW,24,8.4
Brazil,Rodrygo,FW,23,7.6
Brazil,Endrick,FW,18,7.3
France,Mike Maignan,GK,29,7.6
France,Jules Kounde,DF,25,7.5
France,William Saliba,DF,23,7.7
France,Dayot Upamecano,DF,25,7.4
France,Ferland Mendy,DF,29,7.3
France,N'Golo Kante,MF,33,7.5
France,Warren Zaire-Emery,MF,18,7.4
France,Antoine Griezmann,MF,33,7.8
France,Ousmane Dembele,FW,27,7.5
France,Kylian Mbappe,FW,25,8.6
France,Bradley Barcola,FW,22,7.4
France,Randal Kolo Muani,FW,25,7.3
Germany,Manuel Neuer,GK,38,7.2
Germany,Antonio Rudiger,DF,31,7.5
Germany,Jonathan Tah,DF,28,7.3
Germany,Nico Schlotterbeck,DF,24,7.4
Germany,Joshua Kimmich,MF,29,7.4
Germany,Florian Wirtz,MF,21,8.2
Germany,Jamal Musiala,MF,21,8.1
Germany,Pascal Gross,MF,33,7.3
Germany,Kai Havertz,FW,25,7.3
Germany,Leroy Sane,FW,28,7.5
Germany,Deniz Undav,FW,28,7.4
Spain,Unai Simon,GK,27,7.4
Spain,Marc Cucurella,DF,26,7.3
Spain,Robin Le Normand,DF,27,7.4
Spain,Pau Torres,DF,27,7.5
Spain,Rodri,MF,28,8.3
Spain,Pedri,MF,21,7.8
Spain,Dani Olmo,MF,26,7.7
Spain,Fabian Ruiz,MF,28,7.4
Spain,Lamine Yamal,FW,17,8.1
Spain,Mikel Oyarzabal,FW,27,7.6
Spain,Ferran Torres,FW,24,7.4
England,David Raya,GK,28,7.4
England,Jarell Quansah,DF,21,7.1
England,Marc Guehi,DF,24,7.2
England,Ezri Konsa,DF,26,7.2
England,Declan Rice,MF,25,7.8
England,Jude Bellingham,MF,21,8.3
England,Eberechi Eze,MF,26,7.5
England,Bukayo Saka,FW,23,7.9
England,Harry Kane,FW,31,8.2
England,Ollie Watkins,FW,28,7.5
England,Ivan Toney,FW,28,7.4
Portugal,Diogo Costa,GK,25,7.5
Portugal,Ruben Dias,DF,27,7.7
Portugal,Joao Cancelo,DF,30,7.4
Portugal,Nuno Mendes,DF,22,7.5
Portugal,Bruno Fernandes,MF,30,7.9
Portugal,Bernardo Silva,MF,30,7.8
Portugal,Vitinha,MF,24,7.6
Portugal,Rafael Leao,FW,25,7.8
Portugal,Cristiano Ronaldo,FW,39,7.9
Portugal,Goncalo Ramos,FW,23,7.4
Netherlands,Bart Verbruggen,GK,22,7.3
Netherlands,Virgil van Dijk,DF,33,7.8
Netherlands,Nathan Ake,DF,29,7.4
Netherlands,Denzel Dumfries,DF,28,7.3
Netherlands,Frenkie de Jong,MF,27,7.7
Netherlands,Tijjani Reijnders,MF,26,7.5
Netherlands,Xavi Simons,MF,21,7.8
Netherlands,Cody Gakpo,FW,25,7.6
Netherlands,Brian Brobbey,FW,22,7.3
Belgium,Koen Casteels,GK,32,7.3
Belgium,Wout Faes,DF,26,7.2
Belgium,Arthur Theate,DF,24,7.3
Belgium,Zeno Debast,DF,20,7.1
Belgium,Youri Tielemans,MF,27,7.4
Belgium,Amadou Onana,MF,23,7.3
Belgium,Kevin De Bruyne,MF,33,8.1
Belgium,Jeremy Doku,FW,22,7.6
Belgium,Johan Bakayoko,FW,21,7.4
Belgium,Lois Openda,FW,24,7.6
Uruguay,Sergio Rochet,GK,31,7.3
Uruguay,Ronald Araujo,DF,25,7.6
Uruguay,Jose Maria Gimenez,DF,29,7.5
Uruguay,Mathias Olivera,DF,26,7.3
Uruguay,Federico Valverde,MF,26,8.0
Uruguay,Manuel Ugarte,MF,23,7.4
Uruguay,Nicolas De La Cruz,MF,27,7.3
Uruguay,Agustin Canobbio,MF,26,7.2
Uruguay,Facundo Pellistri,FW,22,7.2
Uruguay,Cristian Olivera,FW,22,7.3
Uruguay,Maximiliano Araujo,FW,24,7.1
Colombia,Camilo Vargas,GK,35,7.3
Colombia,Davinson Sanchez,DF,28,7.4
Colombia,Daniel Munoz,DF,28,7.3
Colombia,Johan Mojica,DF,31,7.2
Colombia,Jefferson Lerma,MF,30,7.3
Colombia,James Rodriguez,MF,33,7.7
Colombia,Jhon Arias,MF,26,7.4
Colombia,Luis Diaz,FW,27,7.9
Colombia,Rafael Santos Borre,FW,28,7.3
Japan,Zion Suzuki,GK,22,7.2
Japan,Takehiro Tomiyasu,DF,25,7.4
Japan,Koki Machida,DF,27,7.3
Japan,Wataru Endo,MF,31,7.5
Japan,Kaoru Mitoma,MF,27,7.7
Japan,Takefusa Kubo,MF,23,7.8
Japan,Ayase Ueda,FW,26,7.4
Japan,Keito Nakamura,FW,24,7.2
Korea Republic,Kim Seung-gyu,GK,34,7.2
Korea Republic,Kim Min-jae,DF,27,7.8
Korea Republic,Hong Chul,DF,34,7.0
Korea Republic,Lee Kang-in,MF,23,7.7
Korea Republic,Hwang Hee-chan,MF,28,7.4
Korea Republic,Son Heung-min,FW,32,8.0
Korea Republic,Cho Gue-sung,FW,26,7.2
Morocco,Yassine Bounou,GK,33,7.6
Morocco,Achraf Hakimi,DF,25,7.8
Morocco,Nayef Aguerd,DF,28,7.4
Morocco,Jawad El Yamiq,DF,32,7.2
Morocco,Sofyan Amrabat,MF,28,7.5
Morocco,Hakim Ziyech,MF,31,7.6
Morocco,Azzedine Ounahi,MF,24,7.3
Morocco,Youssef En-Nesyri,FW,27,7.4
Senegal,Edouard Mendy,GK,32,7.4
Senegal,Kalidou Koulibaly,DF,33,7.5
Senegal,Abdou Diallo,DF,28,7.3
Senegal,Cheick Doucoure,MF,24,7.3
Senegal,Pape Matar Sarr,MF,21,7.4
Senegal,Ismaila Sarr,FW,26,7.4
Senegal,Iliman Ndiaye,FW,24,7.3
USA,Matt Turner,GK,30,6.9
USA,Joe Scally,DF,21,7.0
USA,Cameron Carter-Vickers,DF,26,7.1
USA,Tyler Adams,MF,25,7.2
USA,Yunus Musah,MF,21,7.1
USA,Weston McKennie,MF,25,7.2
USA,Christian Pulisic,FW,25,7.6
USA,Folarin Balogun,FW,22,7.3
USA,Ricardo Pepi,FW,21,7.0
Mexico,Guillermo Ochoa,GK,39,7.1
Mexico,Jorge Sanchez,DF,26,7.0
Mexico,Cesar Montes,DF,27,7.2
Mexico,Edson Alvarez,MF,26,7.4
Mexico,Luis Chavez,MF,28,7.1
Mexico,Hirving Lozano,FW,29,7.3
Mexico,Santiago Gimenez,FW,23,7.5
Canada,Maxime Crepeau,GK,30,7.0
Canada,Alistair Johnston,DF,25,7.1
Canada,Kamal Miller,DF,27,7.2
Canada,Stephen Eustaquio,MF,27,7.2
Canada,Jonathan David,FW,24,7.6
Canada,Alphonso Davies,FW,23,7.8
Canada,Tajon Buchanan,FW,25,7.1
Curacao,Eloy Room,GK,35,6.8
Curacao,Cuco Martina,DF,34,6.7
Curacao,Shanon Carmelia,DF,25,6.6
Curacao,Leandro Bacuna,MF,37,6.8
Curacao,Juninho Bacuna,MF,27,7.0
Curacao,Jarchinio Antonia,FW,33,6.9
Curacao,Dyron Daal,FW,30,6.7
Curacao,Brandley Kuwas,FW,32,6.8
Haiti,Johny Placide,GK,36,6.7
Haiti,Adonis Frappier,DF,26,6.6
Haiti,Carlens Arcus,DF,28,6.8
Haiti,Duckens Nazon,MF,30,6.9
Haiti,Frantzdy Pierrot,FW,29,7.1
Panama,Luis Mejia,GK,33,6.9
Panama,Cesar Blackman,DF,26,6.8
Panama,Jose Cordoba,DF,23,7.0
Panama,Anibal Godoy,MF,34,7.0
Panama,Jose Fajardo,FW,30,6.9
Panama,Michael Murillo,FW,28,7.0
Czech Republic,Jindrich Stanek,GK,28,7.1
Czech Republic,Vladimir Coufal,DF,32,7.2
Czech Republic,Ladislav Krejci,MF,25,7.3
Czech Republic,Tomas Soucek,MF,29,7.4
Czech Republic,Patrik Schick,FW,28,7.6
Sweden,Robin Olsen,GK,34,7.1
Sweden,Victor Lindelof,DF,30,7.3
Sweden,Dejan Kulusevski,MF,24,7.6
Sweden,Alexander Isak,FW,24,7.8
Sweden,Viktor Gyokeres,FW,26,7.7
Norway,Orjan Nyland,GK,34,7.0
Norway,Leo Ostigard,DF,24,7.1
Norway,Kristoffer Ajer,DF,26,7.2
Norway,Martin Odegaard,MF,25,8.0
Norway,Sander Berge,MF,26,7.3
Norway,Erling Haaland,FW,24,8.5
Norway,Alexander Sorloth,FW,28,7.6
Switzerland,Yann Sommer,GK,35,7.4
Switzerland,Manuel Akanji,DF,29,7.5
Switzerland,Fabian Schar,DF,32,7.3
Switzerland,Granit Xhaka,MF,31,7.6
Switzerland,Remo Freuler,MF,32,7.3
Switzerland,Xherdan Shaqiri,MF,32,7.4
Austria,Patrick Pentz,GK,27,7.1
Austria,David Alaba,DF,32,7.6
Austria,Philipp Mwene,DF,30,7.1
Austria,Marcel Sabitzer,MF,30,7.5
Austria,Konrad Laimer,MF,27,7.4
Austria,Christoph Baumgartner,MF,25,7.4
Scotland,Angus Gunn,GK,28,7.0
Scotland,Grant Hanley,DF,32,7.0
Scotland,Scott McTominay,MF,27,7.4
Scotland,John McGinn,MF,29,7.3
Scotland,Ryan Christie,MF,29,7.2
Scotland,Che Adams,FW,28,7.1
Turkey,Ugurcan Cakir,GK,28,7.2
Turkey,Merih Demiral,DF,26,7.3
Turkey,Hakan Calhanoglu,MF,30,7.8
Turkey,Arda Guler,MF,19,7.6
Turkey,Kerem Akturkoglu,FW,25,7.5
Bosnia & Herzegovina,Ivan Vasic,GK,27,6.9
Bosnia & Herzegovina,Ermedin Demirovic,FW,26,7.3
Bosnia & Herzegovina,Amar Dedic,MF,22,7.1
Croatia,Dominik Livakovic,GK,29,7.5
Croatia,Josko Gvardiol,DF,22,7.8
Croatia,Luka Modric,MF,38,7.9
Croatia,Marcelo Brozovic,MF,31,7.5
Croatia,Andrej Kramaric,FW,33,7.4
Egypt,Mohamed El Shenawy,GK,35,7.1
Egypt,Mohamed Salah,FW,32,8.3
Egypt,Trezeguet,MF,30,7.1
Algeria,Anthony Mandra,GK,29,7.0
Algeria,Ramy Bensebaini,DF,29,7.3
Algeria,Riyad Mahrez,FW,33,7.7
Cameroon,Andre Onana,GK,28,7.4
Cameroon,Andre-Frank Zambo Anguissa,MF,28,7.4
Cameroon,Vincent Aboubakar,FW,32,7.3
Ghana,Lawrence Ati-Zigi,GK,27,7.0
Ghana,Mohammed Kudus,MF,24,7.6
Ghana,Inaki Williams,FW,30,7.4
Tunisia,Aymen Dahmen,GK,27,7.0
Tunisia,Ellyes Skhiri,MF,29,7.3
Tunisia,Wahbi Khazri,MF,33,7.2
DR Congo,Lionel Mpasi,GK,30,6.9
DR Congo,Chancel Mbemba,DF,30,7.2
DR Congo,Yoane Wissa,FW,27,7.3
Cape Verde,Vozinha,GK,34,6.8
Cape Verde,Stopira,DF,36,6.7
Cape Verde,Garry Rodrigues,MF,33,7.1
Cape Verde,Ryan Mendes,FW,34,7.0
Côte d'Ivoire,Yahia Fofana,GK,25,7.1
Côte d'Ivoire,Simon Adingra,MF,22,7.3
Côte d'Ivoire,Sebastien Haller,FW,30,7.5
Uzbekistan,Umarali Rakhmonaliev,GK,28,6.9
Uzbekistan,Eldor Shomurodov,FW,29,7.2
Uzbekistan,Jaloliddin Masharipov,MF,30,7.1
Jordan,Yazid Abu Layla,GK,30,7.0
Jordan,Yazan Al-Naimat,FW,25,7.2
Jordan,Musa Al-Taamari,MF,27,7.4
Qatar,Meshaal Barsham,GK,26,7.0
Qatar,Akram Afif,FW,27,7.6
Qatar,Almoez Ali,FW,28,7.4
Saudi Arabia,Yassine Bounou,GK,33,7.4
Saudi Arabia,Salem Al-Dawsari,MF,33,7.5
Saudi Arabia,Alexander Mitrovic,FW,30,7.4
Australia,Mathew Ryan,GK,32,7.1
Australia,Harry Souttar,DF,26,7.2
Australia,Mathew Leckie,FW,33,7.2
New Zealand,Oliver Sail,GK,28,6.8
New Zealand,Liberato Cacace,DF,23,6.9
New Zealand,Chris Wood,FW,32,7.2
"""

# Записываем файл с правильной кодировкой UTF-8
with open(CSV_PATH, 'w', encoding='utf-8') as f:
    f.write(csv_data.strip())

# Считаем строки для проверки
lines_count = len(csv_data.strip().split('\n'))

print(f"✅ Файл успешно создан: {CSV_PATH}")
print(f"   Количество строк с данными: {lines_count - 1}")
print("\nТеперь запустите: python import_csv.py")