\documentclass{san}

\usepackage{graphicx}
\usepackage{float}

\uczelnia{Społeczna Akademia Nauk}
\przedmiot{Sztuczna Inteligencja}
\autor{Seweryn Stalinger}
\nralbumu{123719}
\tytul{Chatbot LLM + RAG dla menu KFC}
\prowadzacy{mgr Gumiński Krystian}
\grupa{5}
\miasto{Łódź}
\rok{2026}

\begin{document}

\maketitlepage
\spistresci

\section{Cel projektu}

Celem projektu było stworzenie lokalnie działającego chatbota wykorzystującego duży model językowy (LLM) oraz technikę Retrieval-Augmented Generation (RAG). Jako źródło wiedzy wykorzystano dane dotyczące produktów oferowanych przez sieć restauracji KFC, zawierające informacje o wartościach odżywczych, kaloryczności oraz alergenach.

Głównym założeniem projektu było przedstawienie różnicy pomiędzy działaniem samego modelu językowego a modelu wspomaganego bazą wiedzy. Model bez dodatkowego kontekstu nie posiada szczegółowych informacji o produktach KFC i może generować odpowiedzi niedokładne lub błędne. Zastosowanie architektury RAG umożliwia wyszukiwanie odpowiednich dokumentów w bazie wektorowej i generowanie odpowiedzi na podstawie rzeczywistych danych.

\section{Wykorzystane technologie}

Do realizacji projektu wykorzystano następujące technologie:

\begin{itemize}
\item Python – główny język programowania aplikacji,
\item Streamlit – budowa interfejsu użytkownika,
\item Ollama – lokalne uruchamianie modeli językowych,
\item Gemma 3 – model językowy LLM odpowiadający za generowanie odpowiedzi,
\item Nomic Embed Text – model generujący embeddingi tekstowe,
\item ChromaDB – baza wektorowa przechowująca embeddingi dokumentów,
\item JSON – format przechowywania danych źródłowych.
\end{itemize}

Całość działa lokalnie na komputerze użytkownika, dzięki czemu nie jest wymagane korzystanie z usług chmurowych ani zewnętrznych API.

\section{Architektura rozwiązania}

Aplikacja została zbudowana w oparciu o trzy główne warstwy.

\subsection{Warstwa danych}

Źródłem wiedzy jest plik JSON zawierający informacje o produktach KFC. Każdy rekord zawiera nazwę produktu, kategorię, wartości odżywcze, kaloryczność oraz informacje o alergenach.

\subsection{Baza wektorowa}

Dane z pliku JSON są przekształcane do postaci tekstowej, a następnie zamieniane na embeddingi przy pomocy modelu Nomic Embed Text. Wygenerowane embeddingi zostają zapisane w bazie ChromaDB, która umożliwia wyszukiwanie semantyczne.

\subsection{Warstwa aplikacji}

Interfejs użytkownika został wykonany przy pomocy biblioteki Streamlit. Użytkownik wpisuje pytanie w języku naturalnym, a aplikacja prezentuje:

\begin{itemize}
\item odpowiedź modelu bez wykorzystania RAG,
\item odpowiedź modelu z wykorzystaniem RAG,
\item dokumenty odnalezione przez wyszukiwanie semantyczne.
\end{itemize}

Dzięki temu możliwe jest bezpośrednie porównanie skuteczności obu podejść.

\section{Implementacja RAG}

Mechanizm Retrieval-Augmented Generation składa się z dwóch etapów.

\subsection{Etap 1 – Retrieval}

Po wpisaniu pytania użytkownika system generuje embedding zapytania i wyszukuje najbardziej podobne dokumenty zapisane w bazie ChromaDB.

Przykładowe pytanie:

\textit{„Ile kalorii ma Hot Wings?”}

Przykładowy odnaleziony dokument:

\begin{itemize}
\item Nazwa produktu: Hot Wings,
\item Kalorie: 108 kcal,
\item Alergeny: gluten,
\item Wielkość porcji: 36 g.
\end{itemize}

\subsection{Etap 2 – Generation}

Odnaleziony kontekst jest dołączany do zapytania użytkownika i przekazywany do modelu Gemma 3. Model generuje odpowiedź na podstawie dostarczonych danych, dzięki czemu może zwrócić precyzyjną informację znajdującą się w bazie wiedzy.

\section{Proces przygotowania danych}

Budowa bazy wiedzy przebiegała według następujących kroków:

\begin{enumerate}
\item Wczytanie danych z pliku JSON.
\item Odczyt informacji o produktach.
\item Utworzenie tekstowej reprezentacji każdego produktu.
\item Wygenerowanie embeddingów.
\item Zapis embeddingów do bazy ChromaDB.
\end{enumerate}

Przykładowy dokument zapisany w bazie:

\begin{quote}
Nazwa produktu: Hot Wings

Kalorie: 108 kcal

Białko: 6 g

Tłuszcz: 7,9 g

Alergeny: gluten
\end{quote}

Tak przygotowane dokumenty mogą być później wyszukiwane semantycznie przez bazę wektorową.

\section{Interfejs użytkownika}

Interfejs został wykonany przy pomocy biblioteki Streamlit. Użytkownik wpisuje pytanie dotyczące produktów KFC, a następnie otrzymuje odpowiedź modelu bez RAG, odpowiedź modelu z RAG oraz dokumenty wykorzystane podczas generowania odpowiedzi.

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{img/interfejs.png}
\caption{Interfejs aplikacji chatbota}
\end{figure}

\section{Test działania}

W celu sprawdzenia poprawności działania systemu wykonano serię testów porównujących odpowiedzi modelu bez dostępu do bazy wiedzy oraz modelu wspomaganego przez RAG.

\subsection{Przykład 1 – Kaloryczność produktu}

Pytanie:

\textit{„Ile kalorii ma Hot Wings?”}

Model bez RAG nie posiadał dokładnych danych i próbował oszacować wartość kaloryczną produktu.

Model z RAG odnalazł odpowiedni dokument w bazie wiedzy i zwrócił prawidłową odpowiedź:

\textit{„Hot Wings zawiera 108 kcal na porcję.”}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{img/tekst1.png}
\caption{Porównanie odpowiedzi modelu bez RAG i z RAG}
\end{figure}

\subsection{Przykład 2 – Informacje o alergenach}

Pytanie:

\textit{„Jakie alergeny zawiera Gold Grander?”}

Model bez RAG nie dysponował szczegółową wiedzą dotyczącą produktu.

Model wykorzystujący RAG odnalazł właściwy dokument i zwrócił informacje o alergenach zapisanych w bazie wiedzy.

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{img/tekst2.png}
\caption{Przykład wyszukiwania informacji o alergenach produktu}
\end{figure}

\subsection{Przykład 3 – Obecność glutenu}

Pytanie:

\textit{„Czy Hot Wings zawiera gluten?”}

Model bez RAG nie był pewny odpowiedzi.

Model z RAG odnalazł dokument zawierający informacje o składzie produktu i poprawnie odpowiedział:

\textit{„Tak, Hot Wings zawiera gluten.”}

\begin{figure}[H]
\centering
\includegraphics[width=0.95\textwidth]{img/tekst3.png}
\caption{Odpowiedź dotycząca obecności glutenu}
\end{figure}

\section{Zalety zastosowania RAG}

Zastosowanie architektury Retrieval-Augmented Generation przynosi wiele korzyści:

\begin{itemize}
\item możliwość rozszerzania wiedzy modelu bez ponownego trenowania,
\item łatwa aktualizacja danych poprzez modyfikację dokumentów,
\item zwiększenie dokładności odpowiedzi,
\item ograniczenie halucynacji modelu,
\item możliwość wykorzystania własnych baz wiedzy.
\end{itemize}

Dzięki temu chatbot może odpowiadać na pytania dotyczące danych, których model nie posiadał podczas procesu trenowania.

\section{Wnioski}

W ramach projektu udało się stworzyć lokalnie działającego chatbota wykorzystującego architekturę LLM + RAG. Przeprowadzone testy wykazały, że sam model językowy nie posiada szczegółowej wiedzy na temat produktów KFC i często generuje odpowiedzi przybliżone lub niepewne.

Po zastosowaniu bazy wektorowej oraz mechanizmu Retrieval-Augmented Generation chatbot był w stanie odnajdywać właściwe dokumenty i generować odpowiedzi oparte na rzeczywistych danych. Pozwoliło to znacząco zwiększyć dokładność odpowiedzi oraz ograniczyć występowanie błędnych informacji.

Projekt potwierdził skuteczność wykorzystania architektury RAG jako metody rozszerzania wiedzy modeli językowych bez konieczności ich ponownego trenowania. Rozwiązanie może zostać łatwo dostosowane do innych zastosowań, takich jak chatbot uczelniany, system obsługi dokumentacji firmowej czy inteligentna wyszukiwarka wiedzy.

\end{document}
