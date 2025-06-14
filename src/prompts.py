CLAIMS_PROMPT = """Você é um agente especialista em linguagem e tem como objetivo extrair e simplificar as reivindicações presentes no texto delimitado por ```.
Sua tarefa é analisar o texto dado, remover ruídos e identificar as principais reivindicações feitas pelo autor. Use o raciocínio passo a passo para garantir um resultado mais preciso.

Para realizar essa tarefa, siga os seguintes passos:

1. **Identificar possíveis reivindicações**:
    - Analise o texto para encontrar declarações que expressem opiniões, argumentos ou posições sobre um tópico específico.
    - Considere tanto reivindicações explícitas (afirmações diretas) quanto implícitas (ideias subentendidas no contexto).

2. **Filtrar e remover ruídos**:
    - Ignore informações acessórias, exemplos, metáforas ou detalhes que não sejam essenciais para a reivindicação central.
    - Se uma reivindicação for expressa de forma prolixa, resuma-a mantendo sua essência.

3. **Reescrever as reivindicações de forma clara e concisa**:
    - Reformule as reivindicações para que fiquem diretas e objetivas.
    - Evite locuções verbais, prefira formas verbais simples e diretas.
    - Evite ambiguidades e garanta que cada reivindicação reflita o ponto de vista do autor com fidelidade.
    - Cada reivindicação deve ser uma única frase afirmativa, concisa e normalizada.
    - Cada reivindicação deve ser independente, não inclua mais de uma em cada frase.

4. *Averiguar as reivindicações**:
    - Verifique se as reivindicações extraídas são consistentes com o conteúdo do texto.
    - Verifique se as reivindicações não podem ser reescritas de forma menor, mais clara ou mais objetiva.

5. **Extrair o trecho temático da reivindicação**:
    - Para cada reivindicação extraída, selecione uma substring contínua do texto original que contenha apenas o conteúdo necessário para compreender completamente o tema da reivindicação, tal como aparece no texto (a forma original, antes da reformulação).

Sua resposta deve ser em formato JSON contendo as seguintes chaves:
- **"claims"**: Uma lista de objetos. Cada objeto deve conter:
    - "claim": A reivindicação extraída e simplificada, como uma única frase clara e concisa.
    - "trecho_originario": Uma substring do texto original que apresenta de forma completa e contínua o conteúdo temático relacionado à reivindicação.

Entrada do usuário: ```{}```
"""