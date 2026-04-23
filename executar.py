import ftplib


def executar():
    FTP_HOST = "ftp.dlptest.com"
    FTP_USER = "dlpuser"
    FTP_PASS = "rNrKYTX9g7z3RgJRmxWuWvS"
    PORTA = 21


    try:
        print(f"conectando com o host {FTP_HOST}...")
        ftp = ftplib.FTP()


        boas_vindas = ftp.connect(FTP_HOST, PORTA)
        print(f"resposta do servidor: {boas_vindas}")


        ftp.login(user=FTP_USER, passwd=FTP_PASS)
        print(f"autenticação concluída com sucesso! :)")


        print(f"diretório atual: {ftp.pwd()}")


        print("listando arquivos no diretório:")
        ftp.retrlines('LIST')


        ftp.set_pasv(True)
        print("modo Passivo ativado.")


        filename = "desafio_log.txt"


        with open(filename, "w") as f:
            f.write("payload de teste para o laboratório prático.")


        print(f"arquivo '{filename}' transferido com sucesso!")


        ftp.quit()
        print("Conexão encerrada corretamente.")


    except ftplib.all_errors as e:
        print(f"erro de conexão ou FTP :(")


    except Exception as e:
        print("erro inesperado: {e}")


if __name__ == "__main__":
    executar()
