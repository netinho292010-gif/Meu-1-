# Como colocar os projetos aqui

1. Baixe o arquivo `meus-projetos-ifrn.zip` que está anexado na conversa.
2. No terminal, clone este repositório:

   ```bash
   git clone https://github.com/netinho292010-gif/Meu-1-.git
   cd Meu-1-
   ```

3. Deixe o ZIP na pasta Downloads e execute:

   ```bash
   chmod +x scripts/importar_portfolio.sh
   ./scripts/importar_portfolio.sh "$HOME/Downloads/meus-projetos-ifrn.zip"
   ```

O script coloca os arquivos na pasta `portfolio-academico`. Antes de criar o commit e enviar para o GitHub, ele pede confirmação.

É preciso estar com o Git configurado e conectado à sua conta no computador.
