"""Print "COMPETITION<TAB>LINK" for each competition named: the signed, expiring link Kaggle answers a download of the
competition's one archive with. Meant to be piped straight into fetch.sh on Aurora: the account's key stays here."""
import sys
from kagglesdk.competitions.types.competition_api_service import ApiDownloadDataFilesRequest
from mlebench.utils import authenticate_kaggle_api

api = authenticate_kaggle_api()
for name in sys.argv[1:]:
    try:
        with api.build_kaggle_client() as kaggle:
            request = ApiDownloadDataFilesRequest()
            request.competition_name = name
            response = kaggle.competitions.competition_api_client.download_data_files(request)
            print(name, response.url, sep="\t", flush=True)
            size = response.headers.get("Content-Length")
            response.close()
            host = response.url.split("/")[2]
            print(f"{name}: a link to {host}, {int(size or 0) / 1e9:.2f} GB", file=sys.stderr)
    except Exception as failed:
        print(f"{name}: no link ({type(failed).__name__})", file=sys.stderr)
