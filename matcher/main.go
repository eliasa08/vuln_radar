// Βρίσκει ποιες ευπάθειες αφορούν τα προϊόντα του αρχείου inventory.
package main

import (
	"bufio"
	"encoding/json"
	"fmt"
	"os"
	"strings"
)

type Vuln struct {
	CVE     string `json:"cve"`
	Vendor  string `json:"vendor"`
	Product string `json:"product"`
	Score   int    `json:"score"`
}

func main() {
	if len(os.Args) != 3 {
		fmt.Println("χρήση: go run matcher/main.go web/data.json inventory.txt")
		os.Exit(1)
	}
	raw, err := os.ReadFile(os.Args[1])
	check(err)
	var vulns []Vuln
	check(json.Unmarshal(raw, &vulns))
	file, err := os.Open(os.Args[2])
	check(err)
	defer file.Close()

	found := 0
	lines := bufio.NewScanner(file)
	for lines.Scan() {
		term := strings.ToLower(strings.TrimSpace(lines.Text()))
		if term == "" || strings.HasPrefix(term, "#") {
			continue
		}
		for _, v := range vulns {
			if strings.Contains(strings.ToLower(v.Vendor+" "+v.Product), term) {
				fmt.Printf("%3d  %-18s %s %s\n", v.Score, v.CVE, v.Vendor, v.Product)
				found++
			}
		}
	}
	check(lines.Err())
	fmt.Printf("Σύνολο ευρημάτων: %d\n", found)
}

func check(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
