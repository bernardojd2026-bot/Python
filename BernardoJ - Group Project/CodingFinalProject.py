"""
CIS 3680 Group Project
by Chris Camilleri, Joe Bernardo, Brennan Wheaton
April 2025
"""

import re
import csv

END_HEADER = '*' * 20


def is_report_header(line):
    return line[0] != "1" and "RUN DATE:" in line


def is_summary_header(line):
    return line[0] == "1" and "RUN DATE:" in line


def is_page_header(line):
    return line[0] == "1" and "RUN DATE:" not in line


def process_report_header(line, infile):
    data = {}
    data['RunDate'] = line[12:20].strip()

    while True:
        line = infile.readline()
        if line == '' or END_HEADER in line:
            break
        elif 'COURT DATE:' in line:
            data['Date'] = line[22:30].strip()
            data['Time'] = line[44:52].strip()
            data['Room'] = line[78:].strip()

    return data


def parse_case_data(infile, report_data):
    records = []
    current_record = {}
    charges = []
    needs_fingerprint = False
    ada = ""

    case_start_re = re.compile(r"^\s*(\d+)\s+(\d{2}[A-Z]{2}\s+\d+)\s+([^\s]+,[^\s]+,[^\s]+)\s+([^\s]+,[^\s]+)\s+(\w+)\s+(APT\.|ATTY:|ATTY:WAIVED|WAIVED)?([^\s]*)?\s+(\d+)?")
    charge_re = re.compile(r"^\s+\((\w)\)(.+?)\s+PLEA:\s*(.*?)\s+VER:\s*(.*?)\s*$")
    cls_re = re.compile(r"^\s+CLS:(\w)\s+P:\s*(.*?)\s+L:\s*(.*?)\s+JUDGMENT:(.*?)(?:\s+ADA:\s*(.*))?$")
    bond_re = re.compile(r"\s+BOND:\s+\$?([\d,]*)\s*(\w+)?")

    for line in infile:
        if "DEFENDANT NEEDS TO BE FINGERPRINTED" in line:
            needs_fingerprint = True

        match = case_start_re.match(line)
        if match:
            if current_record and charges:
                for charge in charges:
                    full_record = current_record.copy()
                    full_record.update(charge)
                    records.append(full_record)
                charges.clear()

            current_record = {
                "Date": report_data.get("Date", ""),
                "Time": report_data.get("Time", ""),
                "Room": report_data.get("Room", ""),
                "No": match.group(1).strip(),
                "File Number": match.group(2).strip(),
                "Defendant": match.group(3).strip(),
                "Complainant": match.group(4).strip(),
                "Attorney": match.group(7).strip() if match.group(7) else "",
                "Cont": match.group(8).strip() if match.group(8) else "",
                "Needs Fingerprinted": "Y" if needs_fingerprint else "N",
                "Bond": "",
                "Charge": "",
                "Plea": "",
                "Ver": "",
                "CLS": "",
                "P": "",
                "L": "",
                "Judgement": "",
                "ADA": ""
            }
            needs_fingerprint = False

        elif "BOND:" in line:
            bond_match = bond_re.search(line)
            if bond_match:
                current_record['Bond'] = f"${bond_match.group(1)} {bond_match.group(2)}"

        elif charge_re.match(line):
            charge_match = charge_re.match(line)
            charge_info = {
                "Charge": charge_match.group(2).strip(),
                "Plea": charge_match.group(3).strip(),
                "Ver": charge_match.group(4).strip(),
            }
            charges.append(charge_info)

        elif cls_re.match(line):
            cls_match = cls_re.match(line)
            if charges:
                charges[-1]["CLS"] = cls_match.group(1).strip()
                charges[-1]["P"] = cls_match.group(2).strip()
                charges[-1]["L"] = cls_match.group(3).strip()
                charges[-1]["Judgement"] = cls_match.group(4).strip()
                charges[-1]["ADA"] = cls_match.group(5).strip() if cls_match.group(5) else ""

    if current_record and charges:
        for charge in charges:
            full_record = current_record.copy()
            full_record.update(charge)
            records.append(full_record)

    return records


def export_to_csv(records, filename):
    columns = [
        "Date", "Time", "Room", "No", "File Number", "Defendant", "Complainant",
        "Attorney", "Cont", "Needs Fingerprinted", "Bond", "Charge", "Plea",
        "Ver", "CLS", "P", "L", "Judgement", "ADA"
    ]

    with open(filename, mode='w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def main():
    filename = input("Type out file name: ")
    if not filename:
        filename = 'DISTRICT.DISTRICT_COURT_.04.11.25.AM.000B.CAL.txt'

    with open(filename, 'r') as infile:
        while True:
            line = infile.readline()
            if line == '' or is_summary_header(line):
                break
            elif line.strip() == "":
                continue
            elif is_report_header(line):
                report_data = process_report_header(line, infile)
                break

        infile.seek(0)
        records = parse_case_data(infile, report_data)
        export_to_csv(records, "DistrictCourtOutput.csv")
        print("Data exported to DistrictCourtOutput.csv")


if __name__ == "__main__":
    main()
