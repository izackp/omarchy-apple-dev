//
//  BulkInfo+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "BulkInfo+CoreDataProperties.h"

@implementation BulkInfo (CoreDataProperties)

+ (NSFetchRequest<BulkInfo *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"BulkInfo"];
}

@dynamic expiresAt;
@dynamic identifier;
@dynamic notes;
@dynamic address;

@end
