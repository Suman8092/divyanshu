$root = "c:\Users\suman\Downloads\perez-personal-portfolio-template-2024-10-30-14-22-46-utc\light-version"

# ===== INDEX.HTML =====
$file = "$root\index.html"
$content = [System.IO.File]::ReadAllText($file, [System.Text.Encoding]::UTF8)

# Testimonial 1 - text
$content = $content -replace [regex]::Escape("`"Energistically`r`n                                    build`r`n                                    alternative scenarios`r`n                                    via cross-unit applications. Credibly exploit`r`n                                    one-to-one strategic theme areas and clicks-and-mortar services`""), "`"Divyanshu helped us scale our affiliate revenue by 300% in just 6 months. His strategies are data-driven and results-focused. Highly recommend!`""

# Verify by checking if old text is gone
if ($content -match "Energistically`r`n                                    build`r`n                                    alternative scenarios") {
    Write-Host "WARNING: T1 text still present"
} else {
    Write-Host "T1 text replaced OK"
}

[System.IO.File]::WriteAllText($file, $content, [System.Text.Encoding]::UTF8)
Write-Host "Saved"
