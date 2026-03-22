# MDB to XML Bible Converter

A simple command-line tool for converting **Microsoft Access Bible databases** (`.mdb`) into **XML files compatible with XML based Bible presenter plugins** and other XML-based scripture presentation tools.

This tool was created to simplify converting legacy Bible databases (such as BibleShow MDB exports) into a structured XML format usable in streaming or presentation software.

---

## Features

* Convert `.mdb` Bible databases to structured XML
* Automatically extracts data from required tables (`Bible` and `Structure`)
* Includes **book names, chapter numbers, and verse numbers**
* Uses `mdb-export` from MDB Tools internally (no manual CSV steps required)
* Simple command-line interface
* Works well with XML-based Bible presenters used with OBS
* No external dependencies required

---

## Requirements

Before using the converter, install the following:

### 1. Python

Python 3.8+ is recommended.

Check your version:

```
python --version
```

### 2. MDB Tools

The script relies on `mdb-export` to extract tables from Microsoft Access databases.

Install it on Arch Linux (Using Arch linux so look for your OSes alternative):

```
sudo pacman -S mdbtools
```

Verify installation:

```
mdb-ver
```

---

## Installation

Clone or download the script:

```
git clone https://github.com/yourusername/mdb-bible-converter.git
cd mdb-bible-converter
```

Make the script executable:

```
chmod +x mdb_to_obs_xml.py
```

---

## Usage

Run the converter with the MDB database file and the desired output XML file.

```
./mdb_to_obs_xml.py input_database.mdb output_bible.xml
```

### Example

```
./mdb_to_obs_xml.py yoruba.mdb yoruba_bible.xml
```

The script will:

1. Extract the `Bible` table (verses)
2. Extract the `Structure` table (book metadata)
3. Merge them together
4. Generate the final XML Bible file

---

## Expected Database Structure

The MDB database should contain the following tables:

### Bible

| Column    | Description    |
| --------- | -------------- |
| Book      | Book ID        |
| Chapter   | Chapter number |
| Verse     | Verse number   |
| Scripture | Verse text     |

### Structure

| Column       | Description       |
| ------------ | ----------------- |
| ID           | Book ID           |
| FullTitle    | Full book name    |
| Abbreviation | Book abbreviation |

The converter joins these tables to produce readable book names in the final XML.

---

## Output XML Format

Example output:

```xml
<bible>
  <testament name="Old">
    <book id="1" name="Genesis" abbr="Gen">
      <chapter number="1">
        <verse number="1">In the beginning God created the heaven and the earth.</verse>
        <verse number="2">And the earth was without form...</verse>
      </chapter>
    </book>
  </testament>
</bible>
```

This format is suitable for many XML-based Bible presentation tools.

---

## Workflow

The internal workflow looks like this:

```
MDB Database
     │
     ▼
mdb-export (MDB Tools)
     │
     ▼
Python Parser
     │
     ▼
Structured XML Output
```

---

## Troubleshooting

### `mdb-export: command not found`

Install MDB Tools:

```
sudo pacman -S mdbtools
```

---

### `Error exporting table`

Make sure your database contains the required tables:

```
mdb-tables database.mdb
```

You should see:

```
Bible
Structure
Info
Titles
```

---

### Encoding Issues

If you encounter unusual characters in the output XML, verify the database encoding:

```
mdb-schema database.mdb
```

---

## Example Use Case

This tool is useful when:

* Migrating legacy **church presentation software databases**
* Converting **Yoruba or other language Bibles stored in Access**
* Preparing scripture data for **OBS streaming setups**
* Integrating Bible content with XML-based presentation tools

---

## License

This project is released under the MIT License.

---

## Contributing

Contributions and improvements are welcome.

Possible improvements:

* Support for additional XML schemas
* Automatic book ordering
* Direct streaming conversion for large databases
* Packaging as a pip installable CLI tool

---

## Acknowledgments

This project relies on the excellent MDB Tools project for extracting data from Microsoft Access databases.

