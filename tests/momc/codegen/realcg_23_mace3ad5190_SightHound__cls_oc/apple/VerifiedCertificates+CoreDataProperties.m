//
//  VerifiedCertificates+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "VerifiedCertificates+CoreDataProperties.h"

@implementation VerifiedCertificates (CoreDataProperties)

+ (NSFetchRequest<VerifiedCertificates *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"VerifiedCertificate"];
}

@dynamic data;

@end
