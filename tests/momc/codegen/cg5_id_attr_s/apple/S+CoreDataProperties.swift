//
//  S+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias SCoreDataPropertiesSet = NSSet

extension S {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<S> {
        return NSFetchRequest<S>(entityName: "S")
    }

    @NSManaged public var id: S?

}

extension S : Identifiable {

}
