
import pathlib, urllib.request
DEST = pathlib.Path(__file__).parent / "static" / "images" / "logos"
DEST.mkdir(parents=True, exist_ok=True)
LOGOS = {
 "python.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/python/python-original.svg",
 "flask.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/flask/flask-original.svg",
 "dotnet.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/dot-net/dot-net-original-wordmark.svg",
 "angular.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/angularjs/angularjs-original.svg",
 "typescript.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/typescript/typescript-original.svg",
 "bootstrap.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/bootstrap/bootstrap-original.svg",
 "mysql.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/mysql/mysql-original.svg",
 "postgresql.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/postgresql/postgresql-original.svg",
 "aws.svg":"https://raw.githubusercontent.com/devicons/devicon/master/icons/amazonwebservices/amazonwebservices-original.svg",
}
for name, url in LOGOS.items():
    try:
        print("Descargando", name)
        urllib.request.urlretrieve(url, DEST / name)
    except Exception as e:
        print("No se pudo descargar", name, "->", e)
print("Listo en", DEST)
