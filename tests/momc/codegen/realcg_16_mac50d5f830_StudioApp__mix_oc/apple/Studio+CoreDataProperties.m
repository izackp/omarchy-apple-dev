//
//  Studio+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Studio+CoreDataProperties.h"

@implementation Studio (CoreDataProperties)

+ (NSFetchRequest<Studio *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Studio"];
}

@dynamic email;
@dynamic identifier;
@dynamic logoUrl;
@dynamic name;
@dynamic phone;
@dynamic user;

@end
