# Como importar a coleção para este repositório

O pacote organizado está disponível no anexo ZIP desta conversa. Para colocar a coleção dentro deste repositório usando Linux:

1. Baixe `portfolio-ifrn-organizado-v2.zip` desta conversa.
2. Clone o repositório, caso ainda não esteja no computador:
   ```bash
   git clone https://github.com/netinho292010-gif/Meu-1-.git
   cd Meu-1-
   ```
3. Torne o script executável:
   ```bash
   chmod +x scripts/importar_portfolio.sh
   ```
4. Execute passando o caminho completo do ZIP:
   ```bash
   ./scripts/importar_portfolio.sh "$HOME/Downloads/portfolio-ifrn-organizado-v2.zip"
   ```
   Ajuste o caminho se o arquivo estiver em outra pasta.
5. O script extrai a coleção para `portfolio-academico/`, mostra os arquivos que serão adicionados e pede confirmação antes de criar o commit e antes de fazer o push.

O envio depende de o Git estar autenticado na sua conta do GitHub no computador. O script não apaga nem substitui o README principal do repositório.
