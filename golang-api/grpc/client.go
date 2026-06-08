package grpcclient

import (
	proto "golang-grpc-python/proto"

	"google.golang.org/grpc"
	"google.golang.org/grpc/credentials/insecure"
)

func NewClient() (proto.KTPServiceClient, error) {

	conn, err := grpc.NewClient(
		"localhost:50051",
		grpc.WithTransportCredentials(
			insecure.NewCredentials(),
		),
	)

	if err != nil {
		return nil, err
	}

	return proto.NewKTPServiceClient(conn), nil
}
