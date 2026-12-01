//
//  FaceViewModel+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "FaceViewModel+CoreDataProperties.h"

@implementation FaceViewModel (CoreDataProperties)

+ (NSFetchRequest<FaceViewModel *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"FaceViewModel"];
}

@dynamic createdAt;
@dynamic imageBinary;
@dynamic source;

@end
