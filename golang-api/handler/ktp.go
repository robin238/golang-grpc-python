package handler

import (
	"context"
	"io"

	proto "golang-grpc-python/proto"

	"github.com/gin-gonic/gin"
)

func ScanKTP(
	client proto.KTPServiceClient,
) gin.HandlerFunc {

	return func(c *gin.Context) {

		file, _, err := c.Request.FormFile("image")
		if err != nil {
			c.JSON(400, gin.H{
				"error": err.Error(),
			})
			return
		}

		defer file.Close()

		data, err := io.ReadAll(file)
		if err != nil {
			c.JSON(500, gin.H{
				"error": err.Error(),
			})
			return
		}

		resp, err := client.ScanKTP(
			context.Background(),
			&proto.KTPRequest{
				Image: data,
			},
		)

		if err != nil {
			c.JSON(500, gin.H{
				"error": err.Error(),
			})
			return
		}

		c.JSON(200, resp)
	}
}
