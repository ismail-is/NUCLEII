$response = Invoke-WebRequest -Uri "https://nucleii.in/" -UseBasicParsing
$html = $response.Content
$matches = [regex]::Matches($html, 'https://nucleii\.in/wp-content/uploads/2[^"''\s]*?\.(?:png|jpg|jpeg|webp)')

$urls = @()
foreach ($m in $matches) {
    if (-not ($urls -contains $m.Value)) {
        $urls += $m.Value
    }
}

$urls | Sort-Object
