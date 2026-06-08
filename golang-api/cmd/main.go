package main

import (
	grpcclient "golang-grpc-python/golang-api/grpc"
	"golang-grpc-python/golang-api/handler"

	"github.com/gin-gonic/gin"
)

func main() {

	client, err := grpcclient.NewClient()
	if err != nil {
		panic(err)
	}

	r := gin.Default()

	r.POST(
		"/scan-ktp",
		handler.ScanKTP(client),
	)

	r.Run(":8080")
}
