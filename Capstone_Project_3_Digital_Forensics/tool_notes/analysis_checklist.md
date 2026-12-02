# FTK Imager / Autopsy checklist

## Preservation
- Obtain authorization and define scope.
- Record case ID, examiner, date/time, dataset name/source, filename, size and hash.
- Preserve the original; work from a verified copy.
- Record tool versions, OS, timezone and errors.

## Autopsy
1. Create a case and add the disk image as a data source.
2. Set/document the time zone.
3. Run relevant ingest modules (file type identification, recent activity, deleted files, web artifacts, keyword search, EXIF and logs as available).
4. Review deleted entries, file metadata, browser/download history, recent documents, OS event logs, user accounts and USB/external-device artifacts where present.
5. Export relevant artifacts to a separate folder; hash and log them.

## FTK Imager
1. Add the image as an evidence item.
2. Review partitions, file system, directories and deleted entries.
3. Export selected artifacts separately.
4. Record verification results and logs; corroborate key findings in Autopsy where possible.

## External-device activity
Potential artifacts include USB registry records, device-installation logs, mount history, shortcut/link files, shellbags and event logs. Availability depends on OS/image contents. A connection record does not prove file transfer.

## For each finding
Record finding ID, exact path/source, artifact type, timestamp and time basis, hash if exported, tool/version, screenshot, observation, interpretation, confidence and limitations.
