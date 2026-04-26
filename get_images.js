const fs=require('fs'); console.log([...new Set(fs.readFileSync('nucleii.html','utf8').match(/src="([^"]+\.(png|jpg|jpeg|webp|svg))"/g) || [])].join('\n'))
