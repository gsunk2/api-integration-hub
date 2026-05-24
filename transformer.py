import dicttoxml
import xmltodict
import csv
import io

def json_to_xml(data: dict) -> str:
    xml_bytes = dicttoxml.dicttoxml(
        data, custom_root="root", attr_type=False
    )
    return xml_bytes.decode("utf-8")

def xml_to_json(xml_string: str) -> dict:
    parsed = xmltodict.parse(xml_string)
    return dict(parsed)

def json_to_csv(data: list) -> str:
    if not data:
        return "No data provided"
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)
    return output.getvalue()