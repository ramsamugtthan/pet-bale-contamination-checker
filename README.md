        # pet-bale-contamination-checker

        Evaluate PET bale sample inspections for PVC, moisture, non-PET plastics, and residue limits.

        Part of a plastic-recycling toolkit focused on resin identification codes (RIC #1-#7), sorting workflows, and contamination checks. Built with the Python 3.10+ standard library (zero external dependencies).

        ## Usage

        ```bash
python3 pet_bale_check.py --pet 95.5 --pvc 0.02 --moisture 1.1 --other 3.0
```

        ## Tests

        ```bash
        python3 -m unittest discover -v
        ```

        ## License

        MIT
