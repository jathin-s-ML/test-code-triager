package main

import "fmt"

// DB is a fake database handle used to demonstrate a nil pointer panic.
type DB struct {
	Name string
}

func (db *DB) Query(q string) {
	fmt.Println("querying", db.Name, "with", q)
}

// initDB intentionally leaves the DB pointer nil and then dereferences it.
// Running this will produce:
//   panic: runtime error: invalid memory address or nil pointer dereference
//   main.initDB()
//   	/main.go:20 +0x...
func initDB() {
	var db *DB // nil
	fmt.Println("About to query with nil DB (this will panic)...")
	// This line will cause a panic at runtime.
	db.Query("SELECT 1")
}

func main() {
	initDB()
}

