import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# ============================================================
# ПОЛНАЯ БАЗА ВСЕХ 48 СБОРНЫХ ЧМ-2026
# ============================================================

ALL_TEAMS = {
    # ═══════════════ ХОЗЯЕВА ═══════════════
    "USA": [
        ("Matt Turner", "GK", 31, 7.2), ("Ethan Horvath", "GK", 29, 6.5), ("Sean Johnson", "GK", 35, 6.3),
        ("Antonee Robinson", "DF", 27, 7.5), ("Sergiño Dest", "DF", 24, 7.3), ("Tim Ream", "DF", 37, 7.0),
        ("Chris Richards", "DF", 24, 7.2), ("Cameron Carter-Vickers", "DF", 27, 7.1), ("Joe Scally", "DF", 22, 6.8),
        ("Miles Robinson", "DF", 27, 7.0), ("Auston Trusty", "DF", 25, 6.8),
        ("Weston McKennie", "MF", 25, 7.6), ("Yunus Musah", "MF", 22, 7.3), ("Tyler Adams", "MF", 25, 7.4),
        ("Giovanni Reyna", "MF", 22, 7.5), ("Brenden Aaronson", "MF", 24, 7.0), ("Luca de la Torre", "MF", 26, 6.8),
        ("Malik Tillman", "MF", 22, 7.2), ("Johnny Cardoso", "MF", 23, 7.0),
        ("Christian Pulisic", "FW", 26, 8.3), ("Timothy Weah", "FW", 24, 7.4), ("Folarin Balogun", "FW", 23, 7.5),
        ("Josh Sargent", "FW", 24, 7.1), ("Ricardo Pepi", "FW", 21, 7.2), ("Haji Wright", "FW", 26, 6.9),
    ],
    "Canada": [
        ("Milan Borjan", "GK", 37, 6.8), ("Dayne St. Clair", "GK", 27, 6.5), ("Maxime Crépeau", "GK", 30, 6.5),
        ("Alphonso Davies", "DF", 25, 8.5), ("Alistair Johnston", "DF", 26, 7.2), ("Kamal Miller", "DF", 27, 7.0),
        ("Richie Laryea", "DF", 29, 7.1), ("Derek Cornelius", "DF", 27, 6.8), ("Steven Vitória", "DF", 38, 6.5),
        ("Moïse Bombito", "DF", 24, 6.8), ("Sam Adekugbe", "DF", 29, 6.8),
        ("Stephen Eustáquio", "MF", 27, 7.3), ("Ismaël Koné", "MF", 22, 7.2), ("Jonathan Osorio", "MF", 31, 7.0),
        ("Samuel Piette", "MF", 29, 6.8), ("Mark-Anthony Kaye", "MF", 31, 6.7), ("Ali Ahmed", "MF", 23, 6.8),
        ("Mathieu Choinière", "MF", 25, 6.8),
        ("Jonathan David", "FW", 24, 8.2), ("Cyle Larin", "FW", 29, 7.5), ("Tajon Buchanan", "FW", 25, 7.4),
        ("Liam Millar", "FW", 24, 6.9), ("Jacen Russell-Rowe", "FW", 22, 6.5), ("Theo Bair", "FW", 24, 6.7),
        ("Iké Ugbo", "FW", 25, 6.8),
    ],
    "Mexico": [
        ("Guillermo Ochoa", "GK", 38, 7.0), ("Luis Malagón", "GK", 27, 6.8), ("Raúl Rangel", "GK", 24, 6.5),
        ("César Montes", "DF", 27, 7.2), ("Johan Vásquez", "DF", 25, 7.3), ("Jorge Sánchez", "DF", 27, 7.0),
        ("Jesús Gallardo", "DF", 30, 6.9), ("Gerardo Arteaga", "DF", 25, 7.1), ("Israel Reyes", "DF", 24, 6.8),
        ("Jesús Orozco Chiquete", "DF", 22, 6.8), ("Julián Araujo", "DF", 23, 7.0),
        ("Edson Álvarez", "MF", 26, 7.8), ("Luis Chávez", "MF", 28, 7.4), ("Orbelín Pineda", "MF", 28, 7.3),
        ("Luis Romo", "MF", 29, 7.1), ("Carlos Rodríguez", "MF", 27, 7.0), ("Érick Sánchez", "MF", 24, 6.9),
        ("Sebastián Córdova", "MF", 27, 7.0),
        ("Hirving Lozano", "FW", 28, 7.6), ("Santiago Giménez", "FW", 23, 8.0), ("Raúl Jiménez", "FW", 33, 7.4),
        ("Uriel Antuna", "FW", 27, 7.2), ("Alexis Vega", "FW", 27, 7.1), ("Julián Quiñones", "FW", 27, 7.3),
        ("César Huerta", "FW", 24, 7.0),
    ],

    # ═══════════════ ЮЖНАЯ АМЕРИКА (CONMEBOL) ═══════════════
    "Argentina": [
        ("Emiliano Martínez", "GK", 31, 8.5), ("Franco Armani", "GK", 37, 6.5), ("Gerónimo Rulli", "GK", 32, 6.8),
        ("Cristian Romero", "DF", 26, 8.4), ("Nicolás Otamendi", "DF", 36, 7.5), ("Lisandro Martínez", "DF", 26, 8.0),
        ("Nahuel Molina", "DF", 26, 7.5), ("Nicolás Tagliafico", "DF", 31, 7.3), ("Gonzalo Montiel", "DF", 27, 7.0),
        ("Marcos Acuña", "DF", 32, 7.2), ("Germán Pezzella", "DF", 33, 6.8),
        ("Rodrigo De Paul", "MF", 30, 8.0), ("Enzo Fernández", "MF", 23, 8.2), ("Alexis Mac Allister", "MF", 25, 8.1),
        ("Leandro Paredes", "MF", 30, 7.2), ("Giovani Lo Celso", "MF", 28, 7.5), ("Exequiel Palacios", "MF", 25, 7.3),
        ("Lionel Messi", "FW", 37, 9.5), ("Lautaro Martínez", "FW", 26, 8.7), ("Julián Álvarez", "FW", 24, 8.5),
        ("Ángel Di María", "FW", 36, 8.0), ("Nicolás González", "FW", 26, 7.4), ("Alejandro Garnacho", "FW", 20, 7.3),
        ("Paulo Dybala", "FW", 30, 8.0),
    ],
    "Brazil": [
        ("Alisson", "GK", 31, 8.4), ("Ederson", "GK", 30, 8.0), ("Bento", "GK", 25, 7.0),
        ("Marquinhos", "DF", 30, 8.2), ("Éder Militão", "DF", 26, 8.0), ("Danilo", "DF", 32, 7.5),
        ("Bremer", "DF", 27, 7.8), ("Gabriel Magalhães", "DF", 26, 7.7), ("Vanderson", "DF", 23, 7.2),
        ("Guilherme Arana", "DF", 27, 7.3), ("Yan Couto", "DF", 22, 7.2),
        ("Casemiro", "MF", 32, 7.8), ("Bruno Guimarães", "MF", 26, 8.0), ("Lucas Paquetá", "MF", 26, 7.7),
        ("João Gomes", "MF", 23, 7.2), ("André", "MF", 23, 7.0), ("Andreas Pereira", "MF", 28, 7.1),
        ("Neymar", "FW", 32, 8.5), ("Vinícius Júnior", "FW", 23, 9.0), ("Rodrygo", "FW", 23, 8.3),
        ("Gabriel Martinelli", "FW", 23, 7.8), ("Raphinha", "FW", 27, 8.0), ("Gabriel Jesus", "FW", 27, 7.5),
        ("Richarlison", "FW", 27, 7.5), ("Endrick", "FW", 18, 7.5),
    ],
    "Uruguay": [
        ("Sergio Rochet", "GK", 31, 7.3), ("Franco Israel", "GK", 24, 6.5), ("Santiago Mele", "GK", 27, 6.8),
        ("Ronald Araújo", "DF", 25, 8.5), ("José Giménez", "DF", 29, 8.0), ("Mathías Olivera", "DF", 26, 7.5),
        ("Nahitan Nández", "DF", 28, 7.3), ("Matías Viña", "DF", 26, 7.2), ("Sebastián Cáceres", "DF", 24, 7.0),
        ("Lucas Olaza", "DF", 30, 7.0), ("Bruno Méndez", "DF", 25, 6.8),
        ("Federico Valverde", "MF", 25, 8.8), ("Manuel Ugarte", "MF", 23, 7.7), ("Rodrigo Bentancur", "MF", 27, 7.8),
        ("Giorgian de Arrascaeta", "MF", 30, 7.5), ("Nicolás de la Cruz", "MF", 27, 7.4), ("Maximiliano Araújo", "MF", 24, 7.0),
        ("Darwin Núñez", "FW", 25, 8.0), ("Luis Suárez", "FW", 37, 7.8), ("Facundo Pellistri", "FW", 22, 7.1),
        ("Brian Rodríguez", "FW", 24, 7.0), ("Maxi Gómez", "FW", 27, 7.0), ("Cristian Olivera", "FW", 22, 6.8),
        ("Federico Viñas", "FW", 25, 7.0),
    ],
    "Colombia": [
        ("Camilo Vargas", "GK", 35, 7.5), ("David Ospina", "GK", 35, 7.0), ("Kevin Mier", "GK", 24, 7.0),
        ("Davinson Sánchez", "DF", 28, 7.5), ("Yerry Mina", "DF", 29, 7.3), ("Daniel Muñoz", "DF", 28, 7.6),
        ("Johan Mojica", "DF", 31, 7.0), ("Carlos Cuesta", "DF", 25, 7.1), ("Deiver Machado", "DF", 31, 6.8),
        ("Yerson Mosquera", "DF", 23, 7.0), ("Cristian Borja", "DF", 31, 6.8),
        ("Jefferson Lerma", "MF", 29, 7.5), ("Matheus Uribe", "MF", 33, 7.2), ("James Rodríguez", "MF", 32, 7.8),
        ("Juan Fernando Quintero", "MF", 31, 7.5), ("Jhon Arias", "MF", 26, 7.4), ("Kevin Castaño", "MF", 24, 7.0),
        ("Jorge Carrascal", "MF", 26, 7.0),
        ("Luis Díaz", "FW", 27, 8.7), ("Rafael Santos Borré", "FW", 28, 7.3), ("Jhon Durán", "FW", 20, 7.2),
        ("Luis Sinisterra", "FW", 25, 7.4), ("Jhon Córdoba", "FW", 31, 7.5), ("Mateo Cassierra", "FW", 27, 7.0),
        ("Ian Poveda", "FW", 24, 6.8),
    ],
    "Ecuador": [
        ("Hernán Galíndez", "GK", 37, 7.2), ("Alexander Domínguez", "GK", 37, 6.8), ("Moisés Ramírez", "GK", 24, 6.5),
        ("Piero Hincapié", "DF", 22, 8.0), ("Félix Torres", "DF", 27, 7.3), ("Pervis Estupiñán", "DF", 26, 7.8),
        ("Ángelo Preciado", "DF", 26, 7.5), ("William Pacho", "DF", 22, 7.5), ("Robert Arboleda", "DF", 33, 7.0),
        ("Aníbal Chalá", "DF", 28, 6.8), ("Jackson Porozo", "DF", 24, 7.0),
        ("Moisés Caicedo", "MF", 22, 8.5), ("Carlos Gruezo", "MF", 29, 7.2), ("José Cifuentes", "MF", 25, 7.0),
        ("Alan Franco", "MF", 25, 7.2), ("Joao Ortiz", "MF", 28, 7.0), ("Kendry Páez", "MF", 17, 7.3),
        ("Enner Valencia", "FW", 35, 8.0), ("Gonzalo Plata", "FW", 23, 7.5), ("Kevin Rodríguez", "FW", 24, 7.0),
        ("Ángel Mena", "FW", 36, 7.0), ("Jeremy Sarmiento", "FW", 22, 7.2), ("Jhoanner Chávez", "FW", 22, 6.8),
        ("Nilson Angulo", "FW", 21, 6.8),
    ],
    "Peru": [
        ("Pedro Gallese", "GK", 34, 7.5), ("Carlos Cáceda", "GK", 32, 6.5), ("Renato Solís", "GK", 26, 6.3),
        ("Luis Advíncula", "DF", 34, 7.3), ("Alexander Callens", "DF", 32, 7.2), ("Miguel Trauco", "DF", 31, 7.0),
        ("Carlos Zambrano", "DF", 35, 7.0), ("Luis Abram", "DF", 28, 7.0), ("Marcos López", "DF", 24, 7.0),
        ("Anderson Santamaría", "DF", 32, 6.8), ("Aldo Corzo", "DF", 35, 6.5),
        ("Renato Tapia", "MF", 29, 7.5), ("Yoshimar Yotún", "MF", 34, 7.3), ("Pedro Aquino", "MF", 29, 7.0),
        ("Christofer Gonzales", "MF", 31, 7.2), ("Sergio Peña", "MF", 28, 7.2), ("Wilder Cartagena", "MF", 30, 7.0),
        ("Piero Quispe", "MF", 23, 7.0),
        ("Gianluca Lapadula", "FW", 34, 7.5), ("André Carrillo", "FW", 33, 7.3), ("Bryan Reyna", "FW", 25, 7.0),
        ("Franco Zanelatto", "FW", 24, 6.8), ("Joao Grimaldo", "FW", 21, 7.0), ("Edison Flores", "FW", 30, 7.0),
        ("Alex Valera", "FW", 28, 7.0),
    ],
    "Chile": [
        ("Claudio Bravo", "GK", 41, 7.5), ("Brayan Cortés", "GK", 29, 7.0), ("Gabriel Arias", "GK", 37, 6.5),
        ("Guillermo Maripán", "DF", 30, 7.3), ("Gary Medel", "DF", 37, 7.0), ("Paulo Díaz", "DF", 29, 7.5),
        ("Mauricio Isla", "DF", 36, 7.0), ("Gabriel Suazo", "DF", 27, 7.3), ("Matías Catalán", "DF", 32, 6.8),
        ("Thomas Galdames", "DF", 25, 6.8), ("Nicolás Díaz", "DF", 25, 6.8),
        ("Erick Pulgar", "MF", 30, 7.5), ("Arturo Vidal", "MF", 37, 7.3), ("Charles Aránguiz", "MF", 35, 7.2),
        ("Víctor Méndez", "MF", 24, 7.0), ("Rodrigo Echeverría", "MF", 29, 7.0), ("Darío Osorio", "MF", 20, 7.2),
        ("Marcelino Núñez", "MF", 24, 7.0),
        ("Alexis Sánchez", "FW", 35, 7.8), ("Ben Brereton Díaz", "FW", 25, 7.5), ("Víctor Dávila", "FW", 26, 7.2),
        ("Diego Valdés", "FW", 30, 7.3), ("Eduardo Vargas", "FW", 34, 7.0), ("Alexander Aravena", "FW", 21, 6.8),
        ("Marcos Bolados", "FW", 28, 6.8),
    ],
    "Paraguay": [
        ("Carlos Coronel", "GK", 27, 7.3), ("Antony Silva", "GK", 40, 6.8), ("Santiago Rojas", "GK", 28, 6.5),
        ("Gustavo Gómez", "DF", 30, 7.8), ("Fabián Balbuena", "DF", 32, 7.5), ("Júnior Alonso", "DF", 31, 7.3),
        ("Robert Rojas", "DF", 28, 7.0), ("Omar Alderete", "DF", 27, 7.2), ("Alberto Espínola", "DF", 28, 6.8),
        ("Mateo Gamarra", "DF", 23, 6.8), ("Blas Riveros", "DF", 26, 6.8),
        ("Miguel Almirón", "MF", 30, 8.0), ("Mathías Villasanti", "MF", 27, 7.5), ("Richard Sánchez", "MF", 28, 7.3),
        ("Andrés Cubas", "MF", 28, 7.2), ("Matías Rojas", "MF", 28, 7.3), ("Diego Gómez", "MF", 21, 7.2),
        ("Ramón Sosa", "MF", 24, 7.2),
        ("Julio Enciso", "FW", 20, 7.5), ("Antonio Sanabria", "FW", 28, 7.3), ("Carlos González", "FW", 31, 7.0),
        ("Gabriel Ávalos", "FW", 33, 7.0), ("Ángel Romero", "FW", 32, 7.2), ("Óscar Romero", "FW", 32, 7.0),
        ("Alex Arce", "FW", 29, 7.0),
    ],
    "Bolivia": [
        ("Carlos Lampe", "GK", 37, 6.8), ("Guillermo Viscarra", "GK", 31, 6.5), ("Rubén Cordano", "GK", 25, 6.0),
        ("Luis Haquín", "DF", 26, 7.0), ("Jairo Quinteros", "DF", 23, 6.8), ("Adrián Jusino", "DF", 32, 6.8),
        ("José Sagredo", "DF", 30, 6.8), ("Diego Bejarano", "DF", 32, 6.5), ("Marcelo Suárez", "DF", 22, 6.5),
        ("Roberto Fernández", "DF", 25, 6.8), ("Yomar Rocha", "DF", 21, 6.5),
        ("Leonel Justiniano", "MF", 32, 7.0), ("Gabriel Villamil", "MF", 23, 6.8), ("Ramiro Vaca", "MF", 25, 7.0),
        ("Boris Céspedes", "MF", 29, 6.8), ("Fernando Saucedo", "MF", 34, 6.8), ("Henry Vaca", "MF", 26, 7.0),
        ("Miguel Terceros", "MF", 20, 6.8),
        ("Marcelo Moreno Martins", "FW", 37, 7.5), ("Carmelo Algarañaz", "FW", 28, 7.0), ("Jaume Cuéllar", "FW", 23, 6.8),
        ("Bruno Miranda", "FW", 26, 6.8), ("Lucas Chávez", "FW", 21, 6.5), ("César Menacho", "FW", 25, 6.8),
        ("Jair Reinoso", "FW", 39, 6.5),
    ],

    # ═══════════════ ЕВРОПА (UEFA) ═══════════════
    "France": [
        ("Mike Maignan", "GK", 29, 8.5), ("Brice Samba", "GK", 30, 7.2), ("Alphonse Areola", "GK", 31, 7.0),
        ("William Saliba", "DF", 23, 8.5), ("Ibrahima Konaté", "DF", 25, 8.2), ("Theo Hernández", "DF", 27, 8.3),
        ("Jules Koundé", "DF", 26, 8.0), ("Lucas Hernández", "DF", 28, 7.5), ("Benjamin Pavard", "DF", 28, 7.6),
        ("Dayot Upamecano", "DF", 25, 7.5), ("Ferland Mendy", "DF", 29, 7.3),
        ("Aurélien Tchouaméni", "MF", 24, 8.2), ("Eduardo Camavinga", "MF", 22, 8.0), ("Adrien Rabiot", "MF", 29, 7.8),
        ("Youssouf Fofana", "MF", 25, 7.5), ("Warren Zaïre-Emery", "MF", 18, 7.4), ("N'Golo Kanté", "MF", 33, 7.8),
        ("Manu Koné", "MF", 23, 7.3),
        ("Kylian Mbappé", "FW", 26, 9.5), ("Antoine Griezmann", "FW", 33, 8.5), ("Ousmane Dembélé", "FW", 27, 8.3),
        ("Randal Kolo Muani", "FW", 25, 7.8), ("Kingsley Coman", "FW", 28, 7.8), ("Marcus Thuram", "FW", 26, 7.7),
        ("Bradley Barcola", "FW", 21, 7.5),
    ],
    "England": [
        ("Jordan Pickford", "GK", 30, 7.8), ("Aaron Ramsdale", "GK", 26, 7.3), ("Dean Henderson", "GK", 27, 7.0),
        ("John Stones", "DF", 30, 8.2), ("Kyle Walker", "DF", 34, 8.0), ("Harry Maguire", "DF", 31, 7.5),
        ("Luke Shaw", "DF", 29, 7.5), ("Trent Alexander-Arnold", "DF", 26, 8.3), ("Kieran Trippier", "DF", 33, 7.5),
        ("Marc Guéhi", "DF", 24, 7.3), ("Ezri Konsa", "DF", 26, 7.2), ("Jarrad Branthwaite", "DF", 22, 7.0),
        ("Declan Rice", "MF", 25, 8.5), ("Jude Bellingham", "MF", 21, 9.0), ("Phil Foden", "MF", 24, 8.5),
        ("Conor Gallagher", "MF", 24, 7.3), ("Kobbie Mainoo", "MF", 19, 7.5), ("Cole Palmer", "MF", 22, 8.7),
        ("James Maddison", "MF", 27, 7.8),
        ("Harry Kane", "FW", 30, 9.2), ("Bukayo Saka", "FW", 22, 8.7), ("Marcus Rashford", "FW", 26, 7.8),
        ("Ollie Watkins", "FW", 28, 8.0), ("Jarrod Bowen", "FW", 27, 7.5), ("Ivan Toney", "FW", 28, 7.8),
    ],
    "Spain": [
        ("Unai Simón", "GK", 27, 7.8), ("David Raya", "GK", 28, 7.5), ("Álex Remiro", "GK", 29, 7.2),
        ("Aymeric Laporte", "DF", 30, 8.0), ("Pau Cubarsí", "DF", 17, 7.5), ("Dani Carvajal", "DF", 32, 8.2),
        ("Marc Cucurella", "DF", 26, 7.5), ("Robin Le Normand", "DF", 27, 7.8), ("Alejandro Grimaldo", "DF", 29, 7.8),
        ("Pedro Porro", "DF", 25, 7.5), ("Nacho", "DF", 34, 7.3),
        ("Rodri", "MF", 28, 9.2), ("Pedri", "MF", 21, 8.5), ("Gavi", "MF", 20, 8.0),
        ("Fabián Ruiz", "MF", 28, 7.8), ("Mikel Merino", "MF", 28, 7.7), ("Dani Olmo", "MF", 26, 8.2),
        ("Álex Baena", "MF", 23, 7.5),
        ("Lamine Yamal", "FW", 17, 8.5), ("Álvaro Morata", "FW", 31, 7.8), ("Nico Williams", "FW", 21, 8.3),
        ("Mikel Oyarzabal", "FW", 27, 7.7), ("Joselu", "FW", 34, 7.5), ("Ferran Torres", "FW", 24, 7.5),
        ("Yeremy Pino", "FW", 22, 7.3),
    ],
    "Germany": [
        ("Manuel Neuer", "GK", 38, 8.0), ("Marc-André ter Stegen", "GK", 32, 8.3), ("Oliver Baumann", "GK", 34, 7.0),
        ("Antonio Rüdiger", "DF", 31, 8.3), ("Jonathan Tah", "DF", 28, 7.8), ("Joshua Kimmich", "DF", 29, 8.5),
        ("David Raum", "DF", 26, 7.5), ("Nico Schlotterbeck", "DF", 24, 7.5), ("Benjamin Henrichs", "DF", 27, 7.3),
        ("Robin Koch", "DF", 28, 7.0), ("Waldemar Anton", "DF", 28, 7.2),
        ("İlkay Gündoğan", "MF", 33, 8.2), ("Toni Kroos", "MF", 34, 8.8), ("Jamal Musiala", "MF", 21, 8.8),
        ("Florian Wirtz", "MF", 21, 8.9), ("Pascal Groß", "MF", 33, 7.5), ("Robert Andrich", "MF", 29, 7.2),
        ("Chris Führich", "MF", 26, 7.2),
        ("Kai Havertz", "FW", 25, 8.3), ("Leroy Sané", "FW", 28, 8.0), ("Serge Gnabry", "FW", 29, 7.5),
        ("Niclas Füllkrug", "FW", 31, 7.8), ("Maximilian Beier", "FW", 22, 7.3), ("Deniz Undav", "FW", 28, 7.4),
        ("Thomas Müller", "FW", 35, 7.5),
    ],
    "Portugal": [
        ("Diogo Costa", "GK", 24, 8.2), ("Rui Patrício", "GK", 36, 7.0), ("José Sá", "GK", 31, 7.3),
        ("Rúben Dias", "DF", 27, 8.7), ("João Cancelo", "DF", 30, 8.0), ("Nuno Mendes", "DF", 22, 8.2),
        ("Diogo Dalot", "DF", 25, 7.5), ("António Silva", "DF", 20, 7.8), ("Gonçalo Inácio", "DF", 23, 7.5),
        ("Pepe", "DF", 41, 7.2), ("Nélson Semedo", "DF", 30, 7.0),
        ("Bruno Fernandes", "MF", 29, 8.7), ("Bernardo Silva", "MF", 29, 8.5), ("Vitinha", "MF", 24, 8.0),
        ("João Palhinha", "MF", 29, 7.8), ("Rúben Neves", "MF", 27, 7.5), ("Otávio", "MF", 29, 7.3),
        ("João Neves", "MF", 19, 7.5),
        ("Cristiano Ronaldo", "FW", 40, 8.8), ("Rafael Leão", "FW", 25, 8.5), ("João Félix", "FW", 24, 7.8),
        ("Diogo Jota", "FW", 27, 8.0), ("Pedro Neto", "FW", 24, 7.7), ("Gonçalo Ramos", "FW", 23, 7.8),
        ("Francisco Conceição", "FW", 21, 7.3),
    ],
    "Netherlands": [
        ("Bart Verbruggen", "GK", 21, 7.3), ("Mark Flekken", "GK", 31, 7.2), ("Justin Bijlow", "GK", 26, 7.0),
        ("Virgil van Dijk", "DF", 33, 9.0), ("Nathan Aké", "DF", 29, 8.0), ("Matthijs de Ligt", "DF", 25, 7.8),
        ("Denzel Dumfries", "DF", 28, 7.7), ("Lutsharel Geertruida", "DF", 24, 7.5), ("Micky van de Ven", "DF", 23, 8.0),
        ("Jurriën Timber", "DF", 23, 7.5), ("Stefan de Vrij", "DF", 32, 7.3),
        ("Frenkie de Jong", "MF", 27, 8.5), ("Teun Koopmeiners", "MF", 26, 7.8), ("Ryan Gravenberch", "MF", 22, 7.5),
        ("Jerdy Schouten", "MF", 27, 7.3), ("Xavi Simons", "MF", 21, 8.3), ("Tijjani Reijnders", "MF", 26, 7.7),
        ("Joey Veerman", "MF", 25, 7.3),
        ("Memphis Depay", "FW", 30, 8.0), ("Cody Gakpo", "FW", 25, 8.2), ("Donyell Malen", "FW", 25, 7.5),
        ("Wout Weghorst", "FW", 31, 7.2), ("Brian Brobbey", "FW", 22, 7.3), ("Steven Bergwijn", "FW", 26, 7.2),
        ("Joshua Zirkzee", "FW", 23, 7.5),
    ],
    "Belgium": [
        ("Thibaut Courtois", "GK", 32, 9.0), ("Matz Sels", "GK", 32, 7.3), ("Koen Casteels", "GK", 32, 7.2),
        ("Wout Faes", "DF", 26, 7.3), ("Jan Vertonghen", "DF", 37, 7.0), ("Arthur Theate", "DF", 24, 7.5),
        ("Timothy Castagne", "DF", 28, 7.2), ("Zeno Debast", "DF", 20, 7.0), ("Thomas Meunier", "DF", 32, 7.0),
        ("Maxim De Cuyper", "DF", 23, 7.2), ("Ameen Al-Dakhil", "DF", 22, 6.8),
        ("Kevin De Bruyne", "MF", 33, 9.3), ("Amadou Onana", "MF", 23, 7.5), ("Youri Tielemans", "MF", 27, 7.7),
        ("Orel Mangala", "MF", 26, 7.2), ("Charles De Ketelaere", "MF", 23, 7.5), ("Arthur Vermeeren", "MF", 19, 7.0),
        ("Mandela Keita", "MF", 22, 6.8),
        ("Romelu Lukaku", "FW", 31, 8.5), ("Leandro Trossard", "FW", 30, 7.8), ("Jérémy Doku", "FW", 22, 8.0),
        ("Loïs Openda", "FW", 24, 7.8), ("Dodi Lukebakio", "FW", 26, 7.3), ("Johan Bakayoko", "FW", 21, 7.5),
        ("Roméo Lavia", "FW", 20, 7.0),
    ],
    "Italy": [
        ("Gianluigi Donnarumma", "GK", 25, 8.5), ("Guglielmo Vicario", "GK", 27, 8.0), ("Alex Meret", "GK", 27, 7.5),
        ("Alessandro Bastoni", "DF", 25, 8.5), ("Giovanni Di Lorenzo", "DF", 31, 8.0), ("Federico Dimarco", "DF", 26, 8.2),
        ("Alessandro Buongiorno", "DF", 25, 7.5), ("Matteo Darmian", "DF", 34, 7.2), ("Federico Gatti", "DF", 26, 7.3),
        ("Destiny Udogie", "DF", 21, 7.5), ("Andrea Cambiaso", "DF", 24, 7.3),
        ("Nicolò Barella", "MF", 27, 8.5), ("Federico Chiesa", "MF", 26, 8.2), ("Davide Frattesi", "MF", 24, 7.7),
        ("Manuel Locatelli", "MF", 26, 7.5), ("Lorenzo Pellegrini", "MF", 28, 7.5), ("Jorginho", "MF", 32, 7.5),
        ("Sandro Tonali", "MF", 24, 7.8),
        ("Giacomo Raspadori", "FW", 24, 7.5), ("Mateo Retegui", "FW", 25, 7.8), ("Gianluca Scamacca", "FW", 25, 7.7),
        ("Stephan El Shaarawy", "FW", 31, 7.0), ("Nicolò Zaniolo", "FW", 25, 7.2), ("Riccardo Orsolini", "FW", 27, 7.5),
        ("Federico Gatti", "FW", 26, 7.0),
    ],
    "Croatia": [
        ("Dominik Livaković", "GK", 29, 8.0), ("Ivica Ivušić", "GK", 29, 6.5), ("Nediljko Labrović", "GK", 25, 6.8),
        ("Joško Gvardiol", "DF", 22, 8.8), ("Josip Šutalo", "DF", 24, 7.5), ("Borna Sosa", "DF", 26, 7.3),
        ("Josip Stanišić", "DF", 24, 7.5), ("Josip Juranović", "DF", 28, 7.3), ("Domagoj Vida", "DF", 35, 6.5),
        ("Marin Pongračić", "DF", 27, 7.0), ("Martin Erlić", "DF", 26, 7.0),
        ("Luka Modrić", "MF", 38, 8.8), ("Mateo Kovačić", "MF", 30, 8.2), ("Marcelo Brozović", "MF", 31, 8.0),
        ("Mario Pašalić", "MF", 29, 7.5), ("Lovro Majer", "MF", 26, 7.5), ("Luka Sučić", "MF", 21, 7.2),
        ("Martin Baturina", "MF", 21, 7.0),
        ("Ivan Perišić", "FW", 35, 8.0), ("Andrej Kramarić", "FW", 33, 7.8), ("Bruno Petković", "FW", 29, 7.5),
        ("Ante Budimir", "FW", 33, 7.5), ("Marco Pašalić", "FW", 23, 7.0), ("Josip Brekalo", "FW", 26, 7.0),
        ("Dion Drena Beljo", "FW", 22, 7.0),
    ],
    "Switzerland": [
        ("Yann Sommer", "GK", 35, 8.2), ("Gregor Kobel", "GK", 26, 8.3), ("Yvon Mvogo", "GK", 30, 6.8),
        ("Manuel Akanji", "DF", 29, 8.3), ("Nico Elvedi", "DF", 27, 7.3), ("Ricardo Rodriguez", "DF", 31, 7.2),
        ("Silvan Widmer", "DF", 31, 7.0), ("Fabian Schär", "DF", 32, 7.5), ("Cédric Zesiger", "DF", 26, 7.0),
        ("Ulisses Garcia", "DF", 28, 6.8), ("Bećir Omeragić", "DF", 22, 6.8),
        ("Granit Xhaka", "MF", 31, 8.7), ("Remo Freuler", "MF", 32, 7.5), ("Denis Zakaria", "MF", 27, 7.3),
        ("Michel Aebischer", "MF", 27, 7.2), ("Fabian Rieder", "MF", 22, 7.2), ("Ardon Jashari", "MF", 22, 7.0),
        ("Dan Ndoye", "MF", 23, 7.3),
        ("Xherdan Shaqiri", "FW", 32, 7.5), ("Breel Embolo", "FW", 27, 7.8), ("Zeki Amdouni", "FW", 23, 7.5),
        ("Noah Okafor", "FW", 24, 7.5), ("Ruben Vargas", "FW", 25, 7.3), ("Renato Steffen", "FW", 32, 7.0),
        ("Kwadwo Duah", "FW", 27, 6.8),
    ],
    "Denmark": [
        ("Kasper Schmeichel", "GK", 37, 7.5), ("Frederik Rønnow", "GK", 31, 7.3), ("Mads Hermansen", "GK", 24, 7.0),
        ("Andreas Christensen", "DF", 28, 8.0), ("Joachim Andersen", "DF", 28, 7.5), ("Joakim Mæhle", "DF", 27, 7.3),
        ("Rasmus Kristensen", "DF", 27, 7.2), ("Victor Nelsson", "DF", 25, 7.3), ("Jannik Vestergaard", "DF", 32, 7.0),
        ("Victor Kristiansen", "DF", 21, 7.0), ("Alexander Bah", "DF", 26, 7.2),
        ("Pierre-Emile Højbjerg", "MF", 29, 8.0), ("Christian Eriksen", "MF", 32, 8.0), ("Morten Hjulmand", "MF", 25, 7.5),
        ("Mathias Jensen", "MF", 28, 7.2), ("Mikkel Damsgaard", "MF", 24, 7.3), ("Christian Nørgaard", "MF", 30, 7.2),
        ("Matt O'Riley", "MF", 23, 7.3),
        ("Rasmus Højlund", "FW", 21, 8.2), ("Jonas Wind", "FW", 25, 7.5), ("Andreas Skov Olsen", "FW", 24, 7.7),
        ("Kasper Dolberg", "FW", 26, 7.2), ("Yussuf Poulsen", "FW", 30, 7.2), ("Mohamed Daramy", "FW", 22, 7.0),
        ("Gustav Isaksen", "FW", 23, 7.2),
    ],
    "Austria": [
        ("Patrick Pentz", "GK", 27, 7.0), ("Heinz Lindner", "GK", 34, 6.8), ("Niklas Hedl", "GK", 23, 6.5),
        ("David Alaba", "DF", 32, 8.3), ("Stefan Posch", "DF", 27, 7.5), ("Maximilian Wöber", "DF", 26, 7.3),
        ("Phillipp Mwene", "DF", 30, 7.0), ("Kevin Danso", "DF", 25, 7.5), ("Philipp Lienhart", "DF", 28, 7.3),
        ("Gernot Trauner", "DF", 32, 7.2), ("Leopold Querfeld", "DF", 20, 6.8),
        ("Marcel Sabitzer", "MF", 30, 8.2), ("Konrad Laimer", "MF", 27, 7.8), ("Christoph Baumgartner", "MF", 24, 7.7),
        ("Xaver Schlager", "MF", 27, 7.5), ("Florian Grillitsch", "MF", 29, 7.2), ("Nicolas Seiwald", "MF", 23, 7.3),
        ("Romano Schmid", "MF", 24, 7.2),
        ("Marko Arnautović", "FW", 35, 7.5), ("Michael Gregoritsch", "FW", 30, 7.3), ("Junior Adamu", "FW", 23, 7.0),
        ("Manprit Sarkaria", "FW", 28, 6.8), ("Karim Onisiwo", "FW", 32, 7.0), ("Andreas Weimann", "FW", 32, 7.0),
        ("Muhammed Cham", "FW", 23, 6.8),
    ],
    "Serbia": [
        ("Vanja Milinković-Savić", "GK", 27, 7.5), ("Predrag Rajković", "GK", 28, 7.3), ("Đorđe Petrović", "GK", 24, 7.5),
        ("Nikola Milenković", "DF", 26, 7.8), ("Strahinja Pavlović", "DF", 23, 7.5), ("Miloš Veljković", "DF", 28, 7.2),
        ("Filip Mladenović", "DF", 32, 7.0), ("Strahinja Eraković", "DF", 23, 7.0), ("Srđan Babić", "DF", 28, 7.0),
        ("Nemanja Gudelj", "DF", 32, 7.2), ("Marko Petković", "DF", 31, 6.8),
        ("Sergej Milinković-Savić", "MF", 29, 8.5), ("Dušan Tadić", "MF", 35, 8.0), ("Ivan Ilić", "MF", 23, 7.5),
        ("Saša Lukić", "MF", 27, 7.5), ("Lazar Samardžić", "MF", 22, 7.5), ("Nemanja Maksimović", "MF", 29, 7.2),
        ("Filip Kostić", "MF", 31, 7.5),
        ("Aleksandar Mitrović", "FW", 29, 8.5), ("Dušan Vlahović", "FW", 24, 8.0), ("Luka Jović", "FW", 26, 7.5),
        ("Andrija Živković", "FW", 28, 7.5), ("Nemanja Radonjić", "FW", 28, 7.2), ("Veljko Birmančević", "FW", 26, 7.3),
        ("Dejan Joveljić", "FW", 24, 7.0),
    ],
    "Sweden": [
        ("Robin Olsen", "GK", 34, 7.2), ("Kristoffer Nordfeldt", "GK", 35, 6.5), ("Leopold Wahlstedt", "GK", 25, 6.8),
        ("Victor Lindelöf", "DF", 30, 7.8), ("Isak Hien", "DF", 25, 7.5), ("Ludwig Augustinsson", "DF", 30, 7.2),
        ("Emil Holm", "DF", 24, 7.3), ("Linus Wahlqvist", "DF", 27, 7.0), ("Gabriel Gudmundsson", "DF", 25, 7.0),
        ("Carl Starfelt", "DF", 29, 7.3), ("Hjalmar Ekdal", "DF", 25, 7.0),
        ("Emil Forsberg", "MF", 32, 7.8), ("Dejan Kulusevski", "MF", 24, 8.5), ("Jens Cajuste", "MF", 25, 7.3),
        ("Mattias Svanberg", "MF", 25, 7.2), ("Hugo Larsson", "MF", 20, 7.5), ("Yasin Ayari", "MF", 20, 7.0),
        ("Samuel Gustafson", "MF", 29, 7.0),
        ("Alexander Isak", "FW", 24, 9.0), ("Viktor Gyökeres", "FW", 26, 8.5), ("Anthony Elanga", "FW", 22, 7.5),
        ("Robin Quaison", "FW", 30, 7.0), ("Zlatan Ibrahimović", "FW", 42, 7.0), ("Viktor Claesson", "FW", 32, 7.2),
        ("Gustaf Nilsson", "FW", 27, 7.0),
    ],
    "Poland": [
        ("Wojciech Szczęsny", "GK", 34, 8.0), ("Łukasz Skorupski", "GK", 33, 7.2), ("Marcin Bułka", "GK", 24, 7.5),
        ("Jan Bednarek", "DF", 28, 7.3), ("Jakub Kiwior", "DF", 24, 7.5), ("Paweł Dawidowicz", "DF", 29, 7.2),
        ("Matty Cash", "DF", 27, 7.5), ("Bartosz Bereszyński", "DF", 32, 7.0), ("Tymoteusz Puchacz", "DF", 25, 7.0),
        ("Patryk Peda", "DF", 22, 6.8), ("Sebastian Walukiewicz", "DF", 24, 6.8),
        ("Piotr Zieliński", "MF", 30, 8.3), ("Sebastian Szymański", "MF", 25, 7.5), ("Przemysław Frankowski", "MF", 29, 7.3),
        ("Jakub Moder", "MF", 25, 7.5), ("Damian Szymański", "MF", 29, 7.0), ("Kamil Grosicki", "MF", 36, 7.0),
        ("Michał Skóraś", "MF", 24, 7.2),
        ("Robert Lewandowski", "FW", 36, 9.0), ("Karol Świderski", "FW", 27, 7.5), ("Arkadiusz Milik", "FW", 30, 7.5),
        ("Krzysztof Piątek", "FW", 29, 7.3), ("Adam Buksa", "FW", 28, 7.0), ("Jakub Kamiński", "FW", 22, 7.2),
        ("Nicola Zalewski", "FW", 22, 7.3),
    ],
    "Ukraine": [
        ("Andriy Lunin", "GK", 25, 8.0), ("Anatoliy Trubin", "GK", 23, 7.8), ("Heorhiy Bushchan", "GK", 30, 7.0),
        ("Illia Zabarnyi", "DF", 22, 7.8), ("Oleksandr Zinchenko", "DF", 27, 8.0), ("Vitaliy Mykolenko", "DF", 25, 7.5),
        ("Yukhym Konoplya", "DF", 25, 7.2), ("Mykola Matviyenko", "DF", 28, 7.3), ("Oleksandr Svatok", "DF", 30, 7.0),
        ("Denys Popov", "DF", 25, 6.8), ("Bohdan Mykhaylichenko", "DF", 27, 6.8),
        ("Heorhiy Sudakov", "MF", 22, 7.8), ("Ruslan Malinovskyi", "MF", 31, 7.5), ("Mykhailo Mudryk", "MF", 23, 7.5),
        ("Viktor Tsyhankov", "MF", 26, 7.8), ("Taras Stepanenko", "MF", 35, 7.3), ("Serhiy Sydorchuk", "MF", 33, 7.0),
        ("Volodymyr Brazhko", "MF", 22, 7.0),
        ("Artem Dovbyk", "FW", 27, 8.3), ("Roman Yaremchuk", "FW", 28, 7.5), ("Andriy Yarmolenko", "FW", 35, 7.3),
        ("Vladyslav Vanat", "FW", 22, 7.5), ("Oleksandr Zubkov", "FW", 28, 7.0), ("Nazar Voloshyn", "FW", 22, 6.8),
        ("Danylo Sikan", "FW", 23, 7.0),
    ],
    "Turkey": [
        ("Mert Günok", "GK", 35, 7.5), ("Uğurcan Çakır", "GK", 28, 7.3), ("Altay Bayındır", "GK", 26, 7.0),
        ("Merih Demiral", "DF", 26, 7.5), ("Abdülkerim Bardakcı", "DF", 30, 7.3), ("Ferdi Kadıoğlu", "DF", 24, 7.8),
        ("Zeki Çelik", "DF", 27, 7.5), ("Samet Akaydin", "DF", 30, 7.0), ("Ozan Kabak", "DF", 24, 7.2),
        ("Cenk Özkacar", "DF", 23, 7.0), ("Eren Elmalı", "DF", 24, 6.8),
        ("Hakan Çalhanoğlu", "MF", 30, 8.5), ("Orkun Kökçü", "MF", 23, 7.8), ("Arda Güler", "MF", 19, 8.0),
        ("Salih Özcan", "MF", 26, 7.3), ("İsmail Yüksek", "MF", 25, 7.2), ("Kaan Ayhan", "MF", 29, 7.2),
        ("Yusuf Yazıcı", "MF", 27, 7.3),
        ("Cenk Tosun", "FW", 33, 7.5), ("Barış Alper Yılmaz", "FW", 24, 7.5), ("Kerem Aktürkoğlu", "FW", 25, 7.8),
        ("İrfan Can Kahveci", "FW", 29, 7.3), ("Yunus Akgün", "FW", 24, 7.0), ("Kenan Yıldız", "FW", 19, 7.5),
        ("Semih Kılıçsoy", "FW", 19, 7.3),
    ],
    "Hungary": [
        ("Péter Gulácsi", "GK", 34, 7.8), ("Dénes Dibusz", "GK", 33, 7.2), ("Patrik Demjén", "GK", 26, 6.5),
        ("Willi Orbán", "DF", 31, 8.0), ("Ádám Lang", "DF", 31, 7.2), ("Attila Szalai", "DF", 26, 7.3),
        ("Bendegúz Bolla", "DF", 24, 7.2), ("Zsolt Nagy", "DF", 31, 7.0), ("Milos Kerkez", "DF", 20, 7.5),
        ("Endre Botka", "DF", 30, 6.8), ("Botond Balogh", "DF", 22, 6.8),
        ("Dominik Szoboszlai", "MF", 23, 8.8), ("András Schäfer", "MF", 25, 7.3), ("Callum Styles", "MF", 24, 7.2),
        ("Ádám Nagy", "MF", 29, 7.0), ("László Kleinheisler", "MF", 30, 7.0), ("Mihály Kata", "MF", 22, 6.8),
        ("Roland Sallai", "MF", 27, 7.5),
        ("Barnabás Varga", "FW", 29, 7.5), ("Martin Ádám", "FW", 29, 7.0), ("Roland Sallai", "FW", 27, 7.5),
        ("Kevin Csoboth", "FW", 24, 6.8), ("Dániel Gazdag", "FW", 28, 7.0), ("András Németh", "FW", 21, 7.0),
        ("Zalán Vancsa", "FW", 19, 6.8),
    ],
    "Scotland": [
        ("Angus Gunn", "GK", 28, 7.2), ("Zander Clark", "GK", 32, 6.5), ("Liam Kelly", "GK", 28, 6.3),
        ("Andrew Robertson", "DF", 30, 8.3), ("Kieran Tierney", "DF", 27, 7.8), ("Scott McKenna", "DF", 27, 7.3),
        ("Jack Hendry", "DF", 29, 7.2), ("Ryan Porteous", "DF", 25, 7.3), ("Nathan Patterson", "DF", 22, 7.0),
        ("Aaron Hickey", "DF", 22, 7.5), ("Grant Hanley", "DF", 32, 6.8),
        ("John McGinn", "MF", 29, 8.0), ("Scott McTominay", "MF", 27, 7.8), ("Billy Gilmour", "MF", 23, 7.5),
        ("Callum McGregor", "MF", 31, 7.5), ("Ryan Christie", "MF", 29, 7.3), ("Stuart Armstrong", "MF", 32, 7.2),
        ("Lewis Ferguson", "MF", 25, 7.5),
        ("Che Adams", "FW", 28, 7.5), ("Lyndon Dykes", "FW", 28, 7.2), ("Lawrence Shankland", "FW", 28, 7.3),
        ("Jacob Brown", "FW", 26, 7.0), ("Ben Doak", "FW", 18, 7.0), ("Tommy Conway", "FW", 22, 6.8),
        ("Kevin Nisbet", "FW", 27, 7.0),
    ],

    # ═══════════════ АФРИКА (CAF) ═══════════════
    "Morocco": [
        ("Yassine Bounou", "GK", 33, 8.5), ("Munir Mohamedi", "GK", 35, 7.0), ("El Kajoui", "GK", 28, 6.5),
        ("Achraf Hakimi", "DF", 26, 8.8), ("Romain Saïss", "DF", 34, 7.5), ("Nayef Aguerd", "DF", 28, 7.8),
        ("Noussair Mazraoui", "DF", 26, 7.8), ("Yahya Attiat-Allah", "DF", 29, 7.0), ("Abdel Abqar", "DF", 25, 7.2),
        ("Chadi Riad", "DF", 21, 7.0), ("Adam Masina", "DF", 30, 7.0),
        ("Sofyan Amrabat", "MF", 28, 7.8), ("Azzedine Ounahi", "MF", 24, 7.7), ("Bilal El Khannouss", "MF", 20, 7.5),
        ("Amir Richardson", "MF", 22, 7.0), ("Oussama El Azzouzi", "MF", 23, 6.8), ("Imran Louza", "MF", 25, 7.0),
        ("Ismael Saibari", "MF", 23, 7.0),
        ("Hakim Ziyech", "FW", 31, 8.2), ("Youssef En-Nesyri", "FW", 27, 8.0), ("Brahim Díaz", "FW", 24, 8.0),
        ("Amine Adli", "FW", 24, 7.5), ("Abde Ezzalzouli", "FW", 22, 7.5), ("Tarik Tissoudali", "FW", 31, 7.2),
        ("Ayoub El Kaabi", "FW", 31, 7.5),
    ],
    "Senegal": [
        ("Édouard Mendy", "GK", 32, 7.8), ("Seny Dieng", "GK", 29, 7.0), ("Mory Diaw", "GK", 31, 6.5),
        ("Kalidou Koulibaly", "DF", 33, 8.0), ("Abdou Diallo", "DF", 28, 7.5), ("Fodé Ballo-Touré", "DF", 27, 7.0),
        ("Moussa Niakhaté", "DF", 28, 7.3), ("Ismail Jakobs", "DF", 25, 7.5), ("Youssouf Sabaly", "DF", 31, 7.2),
        ("Mikayil Faye", "DF", 20, 7.0), ("Abdoulaye Seck", "DF", 32, 7.0),
        ("Idrissa Gueye", "MF", 34, 7.8), ("Pape Gueye", "MF", 25, 7.5), ("Lamine Camara", "MF", 20, 7.3),
        ("Pape Matar Sarr", "MF", 21, 7.5), ("Nampalys Mendy", "MF", 32, 7.2), ("Krépin Diatta", "MF", 25, 7.3),
        ("Pathé Ciss", "MF", 30, 7.0),
        ("Sadio Mané", "FW", 32, 8.5), ("Ismaïla Sarr", "FW", 26, 7.8), ("Nicolas Jackson", "FW", 23, 8.0),
        ("Boulaye Dia", "FW", 27, 7.5), ("Iliman Ndiaye", "FW", 24, 7.5), ("Habib Diallo", "FW", 29, 7.3),
        ("Abdallah Sima", "FW", 23, 7.2),
    ],
    "Egypt": [
        ("Mohamed El Shenawy", "GK", 35, 7.3), ("Mohamed Sobhy", "GK", 25, 6.8), ("Ahmed El Shenawy", "GK", 33, 6.5),
        ("Ahmed Hegazi", "DF", 33, 7.0), ("Mohamed Abdelmonem", "DF", 25, 7.5), ("Ahmed Fatouh", "DF", 26, 7.2),
        ("Mohamed Hany", "DF", 28, 7.0), ("Ali Gabr", "DF", 35, 6.8), ("Omar Kamal", "DF", 30, 6.8),
        ("Rami Rabia", "DF", 31, 6.8), ("Hossam Abdelmaguid", "DF", 23, 6.8),
        ("Mohamed Elneny", "MF", 32, 7.0), ("Hamdy Fathy", "MF", 30, 7.2), ("Emam Ashour", "MF", 26, 7.3),
        ("Zizo", "MF", 28, 7.5), ("Mahmoud Trezeguet", "MF", 29, 7.3), ("Marwan Attia", "MF", 25, 7.0),
        ("Ibrahim Adel", "MF", 23, 7.0),
        ("Mohamed Salah", "FW", 32, 9.3), ("Mostafa Mohamed", "FW", 26, 7.5), ("Omar Marmoush", "FW", 25, 8.5),
        ("Mahmoud Kahraba", "FW", 30, 7.0), ("Ahmed Hassan", "FW", 28, 7.3), ("Hussein El Shahat", "FW", 32, 7.2),
        ("Mohamed Sherif", "FW", 28, 7.0),
    ],
    "Nigeria": [
        ("Francis Uzoho", "GK", 25, 6.5), ("Stanley Nwabili", "GK", 28, 7.0), ("Maduka Okoye", "GK", 24, 7.0),
        ("William Troost-Ekong", "DF", 31, 7.5), ("Calvin Bassey", "DF", 24, 7.5), ("Ola Aina", "DF", 27, 7.5),
        ("Zaidu Sanusi", "DF", 27, 7.2), ("Semi Ajayi", "DF", 30, 7.0), ("Bright Osayi-Samuel", "DF", 26, 7.0),
        ("Jordan Torunarigha", "DF", 26, 6.8), ("Kevin Akpoguma", "DF", 29, 7.0),
        ("Wilfred Ndidi", "MF", 27, 7.8), ("Alex Iwobi", "MF", 28, 7.8), ("Frank Onyeka", "MF", 26, 7.3),
        ("Joe Aribo", "MF", 28, 7.2), ("Raphael Onyedika", "MF", 23, 7.0), ("Alhassan Yusuf", "MF", 24, 7.0),
        ("Fisayo Dele-Bashiru", "MF", 23, 7.0),
        ("Victor Osimhen", "FW", 25, 9.0), ("Ademola Lookman", "FW", 26, 8.5), ("Samuel Chukwueze", "FW", 25, 7.8),
        ("Taiwo Awoniyi", "FW", 26, 7.5), ("Victor Boniface", "FW", 23, 8.3), ("Kelechi Iheanacho", "FW", 27, 7.3),
        ("Terem Moffi", "FW", 25, 7.5),
    ],
    "Algeria": [
        ("Anthony Mandrea", "GK", 27, 6.8), ("Alexandre Oukidja", "GK", 36, 6.5), ("Moustapha Zeghba", "GK", 33, 6.3),
        ("Ramy Bensebaini", "DF", 29, 7.5), ("Aïssa Mandi", "DF", 32, 7.2), ("Ahmed Touba", "DF", 26, 7.0),
        ("Youcef Atal", "DF", 28, 7.2), ("Yasser Larouci", "DF", 23, 6.8), ("Zineddine Belaïd", "DF", 25, 6.8),
        ("Rayyan Aït-Nouri", "DF", 23, 7.5), ("Mohamed Amine Tougai", "DF", 23, 7.0),
        ("Ismaël Bennacer", "MF", 26, 8.0), ("Houssem Aouar", "MF", 26, 7.8), ("Ramiz Zerrouki", "MF", 26, 7.3),
        ("Nabil Bentaleb", "MF", 29, 7.0), ("Farès Chaïbi", "MF", 21, 7.5), ("Hicham Boudaoui", "MF", 24, 7.2),
        ("Adem Zorgane", "MF", 24, 7.2),
        ("Riyad Mahrez", "FW", 33, 8.3), ("Saïd Benrahma", "FW", 28, 7.5), ("Amine Gouiri", "FW", 24, 7.8),
        ("Islam Slimani", "FW", 36, 7.0), ("Baghdad Bounedjah", "FW", 32, 7.3), ("Anis Hadj Moussa", "FW", 22, 7.0),
        ("Mohamed Amoura", "FW", 24, 7.5),
    ],
    "Ghana": [
        ("Lawrence Ati-Zigi", "GK", 27, 6.8), ("Richard Ofori", "GK", 30, 6.5), ("Manaf Nurudeen", "GK", 25, 6.3),
        ("Daniel Amartey", "DF", 29, 7.0), ("Alexander Djiku", "DF", 29, 7.3), ("Gideon Mensah", "DF", 25, 7.0),
        ("Alidu Seidu", "DF", 24, 7.0), ("Tariq Lamptey", "DF", 23, 7.3), ("Mohammed Salisu", "DF", 25, 7.5),
        ("Stephan Ambrosius", "DF", 25, 6.8), ("Jerome Opoku", "DF", 25, 6.8),
        ("Thomas Partey", "MF", 31, 8.2), ("Mohammed Kudus", "MF", 23, 8.5), ("André Ayew", "MF", 34, 7.2),
        ("Majeed Ashimeru", "MF", 26, 7.0), ("Salis Abdul Samed", "MF", 24, 7.2), ("Elisha Owusu", "MF", 26, 7.0),
        ("Abdul Fatawu Issahaku", "MF", 20, 7.2),
        ("Jordan Ayew", "FW", 32, 7.3), ("Iñaki Williams", "FW", 30, 7.8), ("Antoine Semenyo", "FW", 24, 7.5),
        ("Ernest Nuamah", "FW", 20, 7.2), ("Osman Bukari", "FW", 25, 7.3), ("Kamaldeen Sulemana", "FW", 22, 7.0),
        ("Brandon Thomas-Asante", "FW", 25, 6.8),
    ],
    "Cameroon": [
        ("André Onana", "GK", 28, 8.3), ("Fabrice Ondoa", "GK", 28, 6.8), ("Devis Epassy", "GK", 31, 6.5),
        ("Jean-Charles Castelletto", "DF", 29, 7.3), ("Nouhou Tolo", "DF", 27, 7.5), ("Collins Fai", "DF", 32, 7.2),
        ("Christopher Wooh", "DF", 23, 7.3), ("Enzo Ebosse", "DF", 25, 7.0), ("Harold Moukoudi", "DF", 26, 7.0),
        ("Oumar Gonzalez", "DF", 25, 6.8), ("Malcom Bokele", "DF", 24, 6.8),
        ("André-Frank Zambo Anguissa", "MF", 28, 8.2), ("Martin Hongla", "MF", 26, 7.3), ("Olivier Ntcham", "MF", 28, 7.2),
        ("Samuel Gouet", "MF", 26, 7.0), ("Pierre Kunde", "MF", 29, 7.0), ("Yvan Neyou", "MF", 27, 6.8),
        ("Carlos Baleba", "MF", 20, 7.2),
        ("Vincent Aboubakar", "FW", 32, 8.0), ("Karl Toko Ekambi", "FW", 32, 7.5), ("Eric Maxim Choupo-Moting", "FW", 35, 7.5),
        ("Bryan Mbeumo", "FW", 25, 7.8), ("Georges-Kévin Nkoudou", "FW", 29, 7.0), ("Frank Magri", "FW", 24, 7.0),
        ("Faris Moumbagna", "FW", 24, 7.2),
    ],
    "Ivory Coast": [
        ("Yahia Fofana", "GK", 24, 7.2), ("Badra Ali Sangaré", "GK", 38, 6.5), ("Charles Folly Ayayi", "GK", 34, 6.3),
        ("Serge Aurier", "DF", 31, 7.5), ("Evan Ndicka", "DF", 25, 8.0), ("Ghislain Konan", "DF", 28, 7.3),
        ("Ousmane Diomande", "DF", 20, 7.5), ("Willy Boly", "DF", 33, 7.2), ("Odilon Kossounou", "DF", 23, 7.5),
        ("Sinaly Diomandé", "DF", 23, 7.0), ("Ismaël Diallo", "DF", 27, 6.8),
        ("Franck Kessié", "MF", 27, 8.3), ("Ibrahim Sangaré", "MF", 26, 8.0), ("Seko Fofana", "MF", 29, 8.0),
        ("Jean Michaël Seri", "MF", 33, 7.2), ("Max Gradel", "MF", 36, 7.0), ("Mario Dorgeles", "MF", 20, 6.8),
        ("Lazare Amani", "MF", 26, 7.0),
        ("Sébastien Haller", "FW", 30, 8.0), ("Nicolas Pépé", "FW", 29, 7.5), ("Jonathan Bamba", "FW", 28, 7.5),
        ("Simon Adingra", "FW", 22, 7.8), ("Karim Konaté", "FW", 20, 7.5), ("Jérémie Boga", "FW", 27, 7.3),
        ("Oumar Diakité", "FW", 20, 7.0),
    ],
    "South Africa": [
        ("Ronwen Williams", "GK", 32, 7.8), ("Veli Mothwa", "GK", 33, 6.8), ("Ricardo Goss", "GK", 30, 6.5),
        ("Mothobi Mvala", "DF", 30, 7.2), ("Grant Kekana", "DF", 31, 7.0), ("Sibongiseni Mthethwa", "DF", 30, 7.0),
        ("Khuliso Mudau", "DF", 29, 7.3), ("Innocent Maela", "DF", 32, 7.0), ("Nkosinathi Sibisi", "DF", 28, 7.0),
        ("Siyanda Xulu", "DF", 32, 6.8), ("Aubrey Modiba", "DF", 29, 7.2),
        ("Themba Zwane", "MF", 35, 7.5), ("Teboho Mokoena", "MF", 27, 7.5), ("Sphephelo Sithole", "MF", 24, 7.2),
        ("Thapelo Morena", "MF", 31, 7.3), ("Jayden Adams", "MF", 23, 7.0), ("Goodman Mosele", "MF", 24, 6.8),
        ("Njabulo Blom", "MF", 24, 7.0),
        ("Percy Tau", "FW", 30, 7.8), ("Zakhele Lepasa", "FW", 27, 7.3), ("Evidence Makgopa", "FW", 24, 7.2),
        ("Mihlali Mayambela", "FW", 28, 7.0), ("Iqraam Rayners", "FW", 28, 7.0), ("Bongokuhle Hlongwane", "FW", 24, 7.2),
        ("Lyle Foster", "FW", 24, 7.5),
    ],
    "Tunisia": [
        ("Aymen Dahmen", "GK", 27, 7.2), ("Bechir Ben Saïd", "GK", 31, 7.0), ("Mouez Hassen", "GK", 29, 6.5),
        ("Montassar Talbi", "DF", 26, 7.5), ("Yassine Meriah", "DF", 31, 7.3), ("Ali Abdi", "DF", 30, 7.2),
        ("Wajdi Kechrida", "DF", 28, 7.0), ("Dylan Bronn", "DF", 29, 7.2), ("Mohamed Dräger", "DF", 28, 7.0),
        ("Oussama Haddadi", "DF", 32, 6.8), ("Alaa Ghram", "DF", 23, 6.8),
        ("Ellyes Skhiri", "MF", 29, 8.0), ("Aïssa Laïdouni", "MF", 27, 7.8), ("Anis Ben Slimane", "MF", 23, 7.3),
        ("Ferjani Sassi", "MF", 32, 7.2), ("Mohamed Ali Ben Romdhane", "MF", 25, 7.3), ("Hannibal Mejbri", "MF", 21, 7.5),
        ("Naïm Sliti", "MF", 32, 7.0),
        ("Wahbi Khazri", "FW", 33, 7.5), ("Seifeddine Jaziri", "FW", 31, 7.2), ("Youssef Msakni", "FW", 33, 7.3),
        ("Taha Yassine Khenissi", "FW", 32, 7.0), ("Elias Achouri", "FW", 25, 7.2), ("Sayfallah Ltaief", "FW", 24, 7.0),
        ("Haythem Jouini", "FW", 31, 6.8),
    ],

    # ═══════════════ АЗИЯ (AFC) ═══════════════
    "Japan": [
        ("Zion Suzuki", "GK", 21, 7.5), ("Keisuke Osako", "GK", 24, 6.8), ("Daiya Maekawa", "GK", 29, 6.8),
        ("Takehiro Tomiyasu", "DF", 25, 8.0), ("Hiroki Ito", "DF", 25, 7.8), ("Ko Itakura", "DF", 27, 7.5),
        ("Yuta Nakayama", "DF", 27, 7.2), ("Shogo Taniguchi", "DF", 33, 7.0), ("Seiya Maikuma", "DF", 26, 7.0),
        ("Hiroki Machida", "DF", 27, 7.2), ("Tsuyoshi Watanabe", "DF", 27, 6.8),
        ("Wataru Endo", "MF", 31, 7.8), ("Hidemasa Morita", "MF", 29, 7.5), ("Ao Tanaka", "MF", 26, 7.5),
        ("Daichi Kamada", "MF", 27, 7.8), ("Ritsu Doan", "MF", 26, 7.8), ("Kaoru Mitoma", "MF", 27, 8.2),
        ("Reo Hatate", "MF", 26, 7.3),
        ("Takefusa Kubo", "FW", 23, 8.3), ("Takumi Minamino", "FW", 29, 7.5), ("Daizen Maeda", "FW", 26, 7.5),
        ("Ayase Ueda", "FW", 26, 7.5), ("Kyogo Furuhashi", "FW", 29, 7.8), ("Junya Ito", "FW", 31, 7.5),
        ("Mao Hosoya", "FW", 22, 7.2),
    ],
    "South Korea": [
        ("Kim Seung-gyu", "GK", 34, 7.2), ("Jo Hyeon-woo", "GK", 33, 7.0), ("Song Bum-keun", "GK", 26, 6.8),
        ("Kim Min-jae", "DF", 27, 8.7), ("Kim Young-gwon", "DF", 34, 7.3), ("Lee Ki-je", "DF", 33, 7.0),
        ("Seol Young-woo", "DF", 25, 7.2), ("Kim Tae-hwan", "DF", 34, 7.0), ("Jung Seung-hyun", "DF", 30, 7.0),
        ("Park Jin-seop", "DF", 28, 6.8), ("Lee Han-beom", "DF", 22, 6.8),
        ("Hwang In-beom", "MF", 28, 7.8), ("Lee Kang-in", "MF", 23, 8.3), ("Lee Jae-sung", "MF", 32, 7.5),
        ("Park Yong-woo", "MF", 30, 7.0), ("Hong Hyun-seok", "MF", 25, 7.3), ("Jung Woo-young", "MF", 34, 7.0),
        ("Bae Jun-ho", "MF", 21, 7.2),
        ("Son Heung-min", "FW", 32, 9.2), ("Hwang Hee-chan", "FW", 28, 8.0), ("Cho Gue-sung", "FW", 26, 7.5),
        ("Oh Hyeon-gyu", "FW", 23, 7.2), ("Jung Sang-bin", "FW", 22, 6.8), ("Um Won-sang", "FW", 25, 7.0),
        ("Yang Min-hyeok", "FW", 18, 7.0),
    ],
    "Iran": [
        ("Alireza Beiranvand", "GK", 31, 7.5), ("Hossein Hosseini", "GK", 32, 6.8), ("Payam Niazmand", "GK", 29, 6.5),
        ("Mohammad Hossein Kanani", "DF", 30, 7.2), ("Shoja Khalilzadeh", "DF", 35, 7.0), ("Ramin Rezaeian", "DF", 34, 7.3),
        ("Milad Mohammadi", "DF", 31, 7.0), ("Ehsan Hajsafi", "DF", 34, 7.0), ("Abolfazl Jalali", "DF", 26, 6.8),
        ("Hossein Moradmand", "DF", 31, 6.8), ("Aref Gholami", "DF", 27, 6.8),
        ("Saeid Ezatolahi", "MF", 27, 7.5), ("Saman Ghoddos", "MF", 31, 7.3), ("Mehdi Torabi", "MF", 30, 7.2),
        ("Alireza Jahanbakhsh", "MF", 30, 7.3), ("Mohammad Mohebi", "MF", 25, 7.0), ("Omid Ebrahimi", "MF", 37, 6.8),
        ("Rouzbeh Cheshmi", "MF", 31, 7.0),
        ("Mehdi Taremi", "FW", 32, 8.5), ("Sardar Azmoun", "FW", 29, 7.8), ("Mehdi Ghayedi", "FW", 25, 7.3),
        ("Reza Asadi", "FW", 28, 7.0), ("Shahriar Moghanlou", "FW", 30, 7.0), ("Karim Ansarifard", "FW", 34, 6.8),
        ("Amirhossein Hosseinzadeh", "FW", 23, 6.8),
    ],
    "Saudi Arabia": [
        ("Mohammed Al-Owais", "GK", 32, 7.0), ("Ahmed Al-Kassar", "GK", 33, 6.5), ("Nawaf Al-Aqidi", "GK", 24, 6.8),
        ("Ali Al-Bulaihi", "DF", 34, 7.2), ("Hassan Tambakti", "DF", 25, 7.0), ("Saud Abdulhamid", "DF", 25, 7.3),
        ("Yasser Al-Shahrani", "DF", 32, 7.0), ("Mohammed Al-Breik", "DF", 31, 7.0), ("Abdulelah Al-Amri", "DF", 27, 7.0),
        ("Ali Lajami", "DF", 28, 7.0), ("Ahmed Bamasoud", "DF", 27, 6.8),
        ("Mohamed Kanno", "MF", 30, 7.2), ("Abdulelah Al-Malki", "MF", 29, 7.0), ("Salem Al-Dawsari", "MF", 33, 7.8),
        ("Faisal Al-Ghamdi", "MF", 23, 7.0), ("Sami Al-Najei", "MF", 27, 7.0), ("Nasser Al-Dawsari", "MF", 25, 6.8),
        ("Musab Al-Juwayr", "MF", 21, 6.8),
        ("Firas Al-Buraikan", "FW", 24, 7.3), ("Saleh Al-Shehri", "FW", 30, 7.2), ("Abdulaziz Al-Bishi", "FW", 30, 7.0),
        ("Haitham Asiri", "FW", 23, 6.8), ("Abdullah Radif", "FW", 21, 7.0), ("Abdulrahman Ghareeb", "FW", 27, 7.0),
        ("Abdullah Al-Hamdan", "FW", 25, 7.0),
    ],
    "Australia": [
        ("Mathew Ryan", "GK", 32, 7.5), ("Joe Gauci", "GK", 24, 6.8), ("Tom Glover", "GK", 26, 6.5),
        ("Harry Souttar", "DF", 26, 7.5), ("Kye Rowles", "DF", 27, 7.2), ("Aziz Behich", "DF", 33, 7.0),
        ("Miloš Degenek", "DF", 30, 7.0), ("Cameron Burgess", "DF", 28, 7.3), ("Jordan Bos", "DF", 21, 7.2),
        ("Nathaniel Atkinson", "DF", 25, 7.0), ("Thomas Deng", "DF", 27, 6.8),
        ("Jackson Irvine", "MF", 31, 7.5), ("Aaron Mooy", "MF", 33, 7.8), ("Riley McGree", "MF", 25, 7.3),
        ("Keanu Baccus", "MF", 26, 7.0), ("Connor Metcalfe", "MF", 24, 7.2), ("Aiden O'Neill", "MF", 26, 7.0),
        ("Alexander Robertson", "MF", 21, 7.0),
        ("Craig Goodwin", "FW", 32, 7.5), ("Mitchell Duke", "FW", 33, 7.0), ("Sam Silvera", "FW", 23, 7.0),
        ("Kusini Yengi", "FW", 25, 7.2), ("Nestory Irankunda", "FW", 18, 7.0), ("Brandon Borrello", "FW", 29, 7.0),
        ("Apostolos Stamatelopoulos", "FW", 25, 7.0),
    ],
    "Qatar": [
        ("Meshaal Barsham", "GK", 26, 7.3), ("Salah Zakaria", "GK", 25, 6.5), ("Saad Al-Sheeb", "GK", 34, 6.5),
        ("Boualem Khoukhi", "DF", 35, 7.0), ("Tarek Salman", "DF", 26, 7.0), ("Homam Ahmed", "DF", 25, 7.2),
        ("Pedro Miguel", "DF", 34, 7.0), ("Sultan Al-Brake", "DF", 28, 6.8), ("Lucas Mendes", "DF", 34, 7.0),
        ("Bassam Al-Rawi", "DF", 26, 7.0), ("Yousef Aymen", "DF", 25, 6.8),
        ("Abdulaziz Hatem", "MF", 34, 7.0), ("Ali Assadalla", "MF", 31, 6.8), ("Mohammed Waad", "MF", 25, 6.8),
        ("Ahmed Fathy", "MF", 28, 6.8), ("Jassem Gaber", "MF", 22, 6.8), ("Mostafa Meshaal", "MF", 22, 6.8),
        ("Ahmed Al Ganehi", "MF", 23, 6.8),
        ("Akram Afif", "FW", 27, 8.5), ("Almoez Ali", "FW", 28, 8.0), ("Ismaeel Mohammad", "FW", 35, 7.0),
        ("Ahmed Al-Rawi", "FW", 20, 6.8), ("Yusuf Abdurisag", "FW", 25, 7.0), ("Khalid Muneer", "FW", 26, 6.8),
        ("Tameem Al-Abdullah", "FW", 21, 6.8),
    ],
    "UAE": [
        ("Khalid Eisa", "GK", 35, 7.2), ("Ali Khaseif", "GK", 37, 6.8), ("Adel Al-Hosani", "GK", 35, 6.3),
        ("Khalifa Al-Hammadi", "DF", 25, 7.2), ("Bandar Al-Ahbabi", "DF", 34, 7.0), ("Abdulla Idrees", "DF", 25, 7.0),
        ("Zayed Sultan", "DF", 23, 6.8), ("Bader Nasser", "DF", 23, 6.8), ("Khaled Al-Dhanhani", "DF", 27, 6.8),
        ("Abdulla Hamad", "DF", 23, 6.8), ("Ahmed Abdulla", "DF", 25, 6.8),
        ("Abdalla Ramadan", "MF", 26, 7.2), ("Majed Hassan", "MF", 33, 7.0), ("Tahnoon Al-Zaabi", "MF", 25, 7.2),
        ("Yahya Nader", "MF", 26, 6.8), ("Ali Saleh", "MF", 24, 7.3), ("Abdulla Al Balushi", "MF", 25, 6.8),
        ("Harib Abdalla", "MF", 22, 7.3),
        ("Caio Canedo", "FW", 34, 7.3), ("Ali Mabkhout", "FW", 33, 7.5), ("Fábio Lima", "FW", 31, 7.8),
        ("Yahya Al Ghassani", "FW", 26, 7.2), ("Sebastián Tagliabúe", "FW", 39, 7.0), ("Sultan Adil", "FW", 20, 7.0),
        ("Bruno Oliveira", "FW", 28, 7.0),
    ],
    "Iraq": [
        ("Jalal Hassan", "GK", 33, 7.0), ("Mohammed Hameed", "GK", 31, 6.5), ("Fahad Talib", "GK", 29, 6.3),
        ("Ali Adnan", "DF", 30, 7.2), ("Rebin Sulaka", "DF", 32, 7.2), ("Hussein Ali", "DF", 22, 7.0),
        ("Mustafa Saadoon", "DF", 23, 6.8), ("Ahmed Yahya", "DF", 27, 6.8), ("Mohanad Jeahze", "DF", 27, 7.0),
        ("Zaid Tahseen", "DF", 23, 6.8), ("Masour Raed", "DF", 22, 6.8),
        ("Amir Al-Ammari", "MF", 27, 7.2), ("Osama Rashid", "MF", 32, 7.0), ("Ibrahim Bayesh", "MF", 24, 7.2),
        ("Zidane Iqbal", "MF", 21, 7.2), ("Amjad Attwan", "MF", 28, 7.0), ("Ali Jasim", "MF", 20, 7.3),
        ("Mohanad Ali", "MF", 24, 7.0),
        ("Aymen Hussein", "FW", 28, 7.5), ("Ali Al-Hamadi", "FW", 22, 7.2), ("Danilo Al-Saed", "FW", 25, 7.0),
        ("Mohanad Ali Kadhim", "FW", 24, 7.0), ("Bassam Qabel", "FW", 24, 6.8), ("Ahmed Yasin", "FW", 33, 6.8),
        ("Hussein Jabbar", "FW", 25, 6.8),
    ],
    "Uzbekistan": [
        ("Utkir Yusupov", "GK", 33, 7.0), ("Botirali Ergashev", "GK", 25, 6.5), ("Valijon Rakhimov", "GK", 28, 6.3),
        ("Khusniddin Aliqulov", "DF", 25, 7.0), ("Rustam Ashurmatov", "DF", 28, 7.2), ("Farrukh Sayfiev", "DF", 33, 7.0),
        ("Sherzod Nasrullaev", "DF", 26, 6.8), ("Abdukodir Khusanov", "DF", 20, 7.3), ("Umar Eshmuradov", "DF", 31, 6.8),
        ("Dostonbek Tursunov", "DF", 29, 6.8), ("Zafarmurod Abdurakhmatov", "DF", 21, 6.8),
        ("Odiljon Xamrobekov", "MF", 28, 7.0), ("Otabek Shukurov", "MF", 28, 7.2), ("Jaloliddin Masharipov", "MF", 30, 7.5),
        ("Jamshid Iskanderov", "MF", 30, 7.0), ("Oybek Bozorov", "MF", 27, 7.0), ("Khojimat Erkinov", "MF", 23, 7.2),
        ("Abbosbek Fayzullaev", "MF", 20, 7.5),
        ("Eldor Shomurodov", "FW", 29, 7.8), ("Igor Sergeev", "FW", 31, 7.2), ("Jasurbek Yakhshiboev", "FW", 27, 7.2),
        ("Bobur Abdikholikov", "FW", 27, 7.0), ("Azizbek Turgunboev", "FW", 29, 7.0), ("Ruslanbek Jiyanov", "FW", 23, 6.8),
        ("Alisher Odilov", "FW", 23, 6.8),
    ],

    # ═══════════════ ОКЕАНИЯ (OFC) ═══════════════
    "New Zealand": [
        ("Max Crocombe", "GK", 30, 6.8), ("Michael Woud", "GK", 25, 6.5), ("Oliver Sail", "GK", 28, 6.8),
        ("Bill Tuiloma", "DF", 29, 7.2), ("Nando Pijnaker", "DF", 25, 7.0), ("Tommy Smith", "DF", 34, 6.8),
        ("Liberato Cacace", "DF", 24, 7.3), ("Tim Payne", "DF", 30, 7.0), ("Dane Ingham", "DF", 25, 6.8),
        ("Tyler Bindon", "DF", 19, 7.0), ("Finn Surman", "DF", 21, 6.8),
        ("Joe Bell", "MF", 25, 7.2), ("Matthew Garbett", "MF", 22, 7.2), ("Marko Stamenic", "MF", 22, 7.0),
        ("Clayton Lewis", "MF", 27, 7.0), ("Alex Rufer", "MF", 28, 7.0), ("Sarpreet Singh", "MF", 25, 7.2),
        ("Callum McCowatt", "MF", 25, 7.0),
        ("Chris Wood", "FW", 32, 8.3), ("Ben Waine", "FW", 23, 7.2), ("Kosta Barbarouses", "FW", 34, 7.0),
        ("Elijah Just", "FW", 24, 7.0), ("Max Mata", "FW", 23, 7.0), ("Oskar van Hattum", "FW", 22, 6.8),
        ("Logan Rogerson", "FW", 26, 6.8),
    ],

    # ═══════════════ СЕВЕРНАЯ АМЕРИКА (CONCACAF) ═══════════════
    "Costa Rica": [
        ("Keylor Navas", "GK", 37, 7.8), ("Kevin Chamorro", "GK", 24, 6.8), ("Patrick Sequeira", "GK", 25, 7.0),
        ("Francisco Calvo", "DF", 32, 7.2), ("Juan Pablo Vargas", "DF", 29, 7.3), ("Jefry Valverde", "DF", 29, 6.8),
        ("Rónald Matarrita", "DF", 30, 7.0), ("Joseph Mora", "DF", 31, 6.8), ("Keysher Fuller", "DF", 30, 7.0),
        ("Alexis Gamboa", "DF", 25, 6.8), ("Haxzel Quirós", "DF", 24, 6.8),
        ("Celso Borges", "MF", 36, 7.2), ("Brandon Aguilera", "MF", 21, 7.3), ("Jefferson Brenes", "MF", 27, 7.0),
        ("Aarón Suárez", "MF", 22, 7.0), ("Orlando Galo", "MF", 24, 7.0), ("Jewison Bennette", "MF", 20, 7.0),
        ("Álvaro Zamora", "MF", 22, 7.0),
        ("Joel Campbell", "FW", 32, 7.5), ("Manfred Ugalde", "FW", 22, 7.5), ("Anthony Contreras", "FW", 24, 7.3),
        ("Josimar Alcócer", "FW", 20, 7.0), ("Kenneth Vargas", "FW", 22, 7.2), ("Johan Venegas", "FW", 35, 7.0),
        ("Andy Rojas", "FW", 19, 6.8),
    ],
    "Panama": [
        ("Luis Mejía", "GK", 33, 7.2), ("Orlando Mosquera", "GK", 29, 7.0), ("César Samudio", "GK", 29, 6.3),
        ("Michael Murillo", "DF", 28, 7.3), ("Fidel Escobar", "DF", 29, 7.2), ("Eric Davis", "DF", 33, 7.0),
        ("Andrés Andrade", "DF", 25, 7.2), ("Roderick Miller", "DF", 32, 6.8), ("César Blackman", "DF", 26, 7.0),
        ("Iván Anderson", "DF", 26, 6.8), ("Edgardo Fariña", "DF", 23, 6.8),
        ("Aníbal Godoy", "MF", 34, 7.3), ("Adalberto Carrasquilla", "MF", 25, 7.5), ("Edgar Bárcenas", "MF", 30, 7.3),
        ("Cristian Martínez", "MF", 27, 7.0), ("José Luis Rodríguez", "MF", 26, 7.2), ("Kahiser Lenis", "MF", 24, 7.0),
        ("Jovani Welch", "MF", 24, 6.8),
        ("José Fajardo", "FW", 31, 7.3), ("Ismael Díaz", "FW", 27, 7.2), ("Alfredo Stephens", "FW", 29, 7.0),
        ("Gabriel Torres", "FW", 35, 6.8), ("Tomás Rodríguez", "FW", 25, 6.8), ("Cecilio Waterman", "FW", 33, 7.0),
        ("Ricardo Phillips", "FW", 23, 6.8),
    ],
    "Jamaica": [
        ("Andre Blake", "GK", 33, 7.5), ("Jahmali Waite", "GK", 25, 6.8), ("Coniah Boyce-Clarke", "GK", 21, 6.3),
        ("Ethan Pinnock", "DF", 31, 8.0), ("Michail Antonio", "DF", 34, 7.5), ("Damion Lowe", "DF", 31, 7.2),
        ("Greg Leigh", "DF", 29, 7.0), ("Dexter Lembikisa", "DF", 20, 7.0), ("Di'Shon Bernard", "DF", 23, 7.0),
        ("Amari'i Bell", "DF", 30, 7.0), ("Tayvon Gray", "DF", 22, 6.8),
        ("Bobby De Cordova-Reid", "MF", 31, 7.5), ("Kasey Palmer", "MF", 27, 7.2), ("Daniel Johnson", "MF", 31, 7.0),
        ("Joel Latibeaudiere", "MF", 24, 7.0), ("Karoy Anderson", "MF", 19, 6.8), ("Kevon Lambert", "MF", 27, 6.8),
        ("Alex Marshall", "MF", 26, 6.8),
        ("Leon Bailey", "FW", 27, 8.2), ("Shamar Nicholson", "FW", 27, 7.5), ("Demarai Gray", "FW", 28, 7.5),
        ("Kaheim Dixon", "FW", 19, 7.0), ("Cory Burke", "FW", 32, 7.0), ("Romario Williams", "FW", 30, 6.8),
        ("Dujuan Richards", "FW", 18, 6.8),
    ],
    "Honduras": [
        ("Luis López", "GK", 30, 6.8), ("Edrick Menjívar", "GK", 31, 6.5), ("Marlon Licona", "GK", 26, 6.0),
        ("Denil Maldonado", "DF", 26, 7.0), ("Maylor Núñez", "DF", 28, 6.8), ("Wesly Decas", "DF", 25, 6.8),
        ("Andy Najar", "DF", 31, 7.0), ("Joseph Rosales", "DF", 23, 7.0), ("Devron García", "DF", 28, 6.8),
        ("Allans Vargas", "DF", 30, 6.8), ("Vega", "DF", 24, 6.8),
        ("Kervin Arriaga", "MF", 26, 7.2), ("Bryan Acosta", "MF", 30, 7.2), ("Jorge Álvarez", "MF", 26, 7.0),
        ("Rigoberto Rivas", "MF", 26, 7.0), ("Deybi Flores", "MF", 28, 7.0), ("David Ruiz", "MF", 20, 7.2),
        ("Edwin Rodríguez", "MF", 24, 7.0),
        ("Alberth Elis", "FW", 28, 7.5), ("Romell Quioto", "FW", 33, 7.2), ("Anthony Lozano", "FW", 31, 7.2),
        ("Luis Palma", "FW", 24, 7.5), ("Bryan Róchez", "FW", 29, 7.0), ("Rubilio Castillo", "FW", 33, 6.8),
        ("Marco Aceituno", "FW", 20, 6.8),
    ],
    "El Salvador": [
        ("Mario González", "GK", 27, 6.5), ("Tomas Romero", "GK", 23, 6.8), ("Óscar Pleitez", "GK", 30, 6.3),
        ("Ronald Rodríguez", "DF", 26, 6.8), ("Roberto Domínguez", "DF", 27, 6.8), ("Bryan Tamacas", "DF", 29, 7.0),
        ("Alex Roldan", "DF", 28, 7.2), ("Eriq Zavaleta", "DF", 32, 7.0), ("Romulo Villalobos", "DF", 27, 6.8),
        ("Jorge Cruz", "DF", 24, 6.8), ("Nelson Blanco", "DF", 25, 6.8),
        ("Narciso Orellana", "MF", 29, 7.0), ("Bryan Landaverde", "MF", 29, 6.8), ("Jairo Henríquez", "MF", 31, 7.2),
        ("Darwin Cerén", "MF", 34, 7.0), ("Leonardo Menjívar", "MF", 23, 7.0), ("Eric Calvillo", "MF", 26, 7.0),
        ("Christian Martínez", "MF", 29, 7.0),
        ("Brayan Gil", "FW", 23, 7.2), ("Emerson Mauricio", "FW", 22, 6.8), ("Nathan Ordaz", "FW", 21, 6.8),
        ("Nelson Bonilla", "FW", 34, 6.8), ("Joaquín Rivas", "FW", 32, 6.8), ("Styven Vásquez", "FW", 21, 6.8),
        ("Kevin Santamaría", "FW", 33, 6.8),
    ],
}

# ============================================================
# СОЗДАНИЕ БАЗЫ ДАННЫХ
# ============================================================

def create_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("DROP TABLE IF EXISTS player_profiles")
    cursor.execute("DROP TABLE IF EXISTS team_profiles")
    
    cursor.execute("""
        CREATE TABLE player_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT NOT NULL,
            player_name TEXT NOT NULL,
            position TEXT NOT NULL,
            age INTEGER,
            rating REAL,
            attack_utility REAL,
            defense_utility REAL,
            match_utility REAL,
            source_provider TEXT DEFAULT 'curated-wc2026',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE team_profiles (
            team_name TEXT PRIMARY KEY,
            attack_strength REAL,
            defense_strength REAL,
            form_strength REAL,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    total_players = 0
    team_stats = {}
    
    print("=" * 70)
    print("  ПОЛНАЯ БАЗА ВСЕХ 48 СБОРНЫХ ЧМ-2026")
    print("=" * 70)
    
    for team, players in ALL_TEAMS.items():
        print(f"  {team:<20} ", end="")
        
        team_stats[team] = {'att': [], 'def': [], 'form': []}
        team_count = 0
        
        for name, pos, age, rating in players:
            if pos == 'GK':
                att_util = rating * 5
                def_util = rating * 12
            elif pos == 'DF':
                att_util = rating * 7
                def_util = rating * 11
            elif pos == 'MF':
                att_util = rating * 9
                def_util = rating * 9
            else:
                att_util = rating * 11
                def_util = rating * 7
            
            match_util = (att_util + def_util) / 2
            
            cursor.execute("""
                INSERT INTO player_profiles 
                (team_name, player_name, position, age, rating, attack_utility, defense_utility, match_utility)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (team, name, pos, age, rating, att_util, def_util, match_util))
            
            team_stats[team]['att'].append(att_util)
            team_stats[team]['def'].append(def_util)
            team_stats[team]['form'].append(match_util)
            team_count += 1
        
        print(f"✅ {team_count} игроков")
        total_players += team_count
    
    print("\n" + "=" * 70)
    print("  РАСЧЕТ СИЛЫ КОМАНД (топ-11 игроков)")
    print("=" * 70)
    
    for team, stats in team_stats.items():
        if stats['att'] and stats['def'] and stats['form']:
            att_avg = sum(sorted(stats['att'], reverse=True)[:11]) / min(11, len(stats['att']))
            def_avg = sum(sorted(stats['def'], reverse=True)[:11]) / min(11, len(stats['def']))
            form_avg = sum(sorted(stats['form'], reverse=True)[:11]) / min(11, len(stats['form']))
            
            cursor.execute("""
                INSERT INTO team_profiles (team_name, attack_strength, defense_strength, form_strength)
                VALUES (?, ?, ?, ?)
            """, (team, att_avg, def_avg, form_avg))
    
    conn.commit()
    
    # Топ-10 команд по силе
    print("\n🏆 ТОП-10 СБОРНЫХ ПО СИЛЕ:")
    cursor.execute("SELECT team_name, (attack_strength + defense_strength + form_strength)/3 as avg FROM team_profiles ORDER BY avg DESC LIMIT 10")
    for i, (team, avg) in enumerate(cursor.fetchall(), 1):
        print(f"  {i:2}. {team:<20} {avg:.1f}")
    
    conn.close()
    
    print(f"\n{'='*70}")
    print(f"  ✅ БАЗА ГОТОВА!")
    print(f"  📁 {DB_PATH}")
    print(f"  👥 Всего игроков: {total_players}")
    print(f"  🏆 Всего сборных: {len(ALL_TEAMS)}")
    print(f"{'='*70}")

if __name__ == "__main__":
    create_database()