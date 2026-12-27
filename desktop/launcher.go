// Night Shift desktop launcher. Only the packed game is served on loopback.
package main

import (
	_ "embed"
	"flag"
	"fmt"
	"log"
	"net"
	"net/http"
	"os"
	"os/exec"
	"os/signal"
	"path/filepath"
	"runtime"
	"strconv"
	"time"
)

//go:embed index.html
var game []byte

// The fixed origin keeps browser storage stable between upgrades.
// Never switch to an unknown instance if that port is busy.
const address = "127.0.0.1:49637"
const home = "http://" + address + "/"

func serveGame(w http.ResponseWriter, r *http.Request) {
	if r.Host != address {
		http.Error(w, "Invalid host", http.StatusForbidden)
		return
	}
	if r.Method != http.MethodGet && r.Method != http.MethodHead {
		w.Header().Set("Allow", "GET, HEAD")
		http.Error(w, "Method not allowed", http.StatusMethodNotAllowed)
		return
	}
	if r.URL.Path != "/" && r.URL.Path != "/index.html" {
		http.NotFound(w, r)
		return
	}
	h := w.Header()
	h.Set("Content-Type", "text/html; charset=utf-8")
	h.Set("Content-Length", strconv.Itoa(len(game)))
	h.Set("Cache-Control", "no-store")
	h.Set("Content-Security-Policy", "frame-ancestors 'none'; base-uri 'none'; object-src 'none'; form-action 'none'")
	h.Set("X-Content-Type-Options", "nosniff")
	if r.Method == http.MethodGet {
		_, _ = w.Write(game)
	}
}

func openWindow() error {
	var cmd *exec.Cmd
	switch runtime.GOOS {
	case "windows":
		for _, root := range []string{"ProgramFiles(x86)", "ProgramFiles", "LocalAppData"} {
			dir := os.Getenv(root)
			if !filepath.IsAbs(dir) {
				continue
			}
			for _, exe := range []string{"Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"} {
				path := filepath.Join(dir, exe)
				if _, err := os.Stat(path); err == nil {
					cmd = exec.Command(path, "--app="+home)
					break
				}
			}
			if cmd != nil {
				break
			}
		}
		if cmd == nil {
			cmd = exec.Command("rundll32.exe", "url.dll,FileProtocolHandler", home)
		}
	case "darwin":
		cmd = exec.Command("/usr/bin/open", home)
	default:
		cmd = exec.Command("xdg-open", home)
	}
	if err := cmd.Start(); err != nil {
		return err
	}
	go func() { _ = cmd.Wait() }()
	return nil
}

func main() {
	manual := flag.Bool("serve", false, "print the local game address without opening a window")
	flag.Parse()
	l, err := net.Listen("tcp4", address)
	if err != nil {
		log.Fatal("Cannot start Night Shift. Close an earlier launcher and retry. ", err)
	}
	defer l.Close()
	fmt.Println("NIGHT SHIFT    /    DOCK 09")
	fmt.Println(home)
	fmt.Println("Keep this launcher open while playing. Press Ctrl+C here to stop.")
	server := &http.Server{Handler: http.HandlerFunc(serveGame), ReadHeaderTimeout: 5 * time.Second,
		WriteTimeout: 30 * time.Second, IdleTimeout: 30 * time.Second, MaxHeaderBytes: 16384}
	quit := make(chan os.Signal, 1)
	signal.Notify(quit, os.Interrupt)
	go func() { <-quit; _ = server.Close() }()
	if !*manual {
		if err := openWindow(); err != nil {
			fmt.Println("Open the address above in a desktop browser.")
		}
	}
	if err := server.Serve(l); err != nil && err != http.ErrServerClosed {
		log.Fatal(err)
	}
}
