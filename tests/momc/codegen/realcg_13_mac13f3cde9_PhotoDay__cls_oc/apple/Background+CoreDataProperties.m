//
//  Background+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Background+CoreDataProperties.h"

@implementation Background (CoreDataProperties)

+ (NSFetchRequest<Background *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Background"];
}

@dynamic backgroundCollectionId;
@dynamic createdAt;
@dynamic identifier;
@dynamic imageUrl;
@dynamic updatedAt;

@end
